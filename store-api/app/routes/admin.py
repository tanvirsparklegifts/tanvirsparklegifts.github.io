import hmac
from decimal import Decimal, InvalidOperation
from typing import Literal

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.config import get_settings
from app.db import SessionLocal
from app.models import Product, ProductStatus

router = APIRouter(prefix="/api/v1/admin", tags=["admin"])


def require_admin(authorization: str | None = Header(default=None)) -> None:
    expected = get_settings().admin_api_key
    if not expected:
        raise HTTPException(status_code=503, detail="Admin access is not configured")
    scheme, _, supplied = (authorization or "").partition(" ")
    if scheme.lower() != "bearer" or not supplied or not hmac.compare_digest(supplied, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin credentials")


class ProductInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    sku: str = Field(min_length=2, max_length=80, pattern=r"^[A-Za-z0-9._-]+$")
    slug: str = Field(min_length=2, max_length=160, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    title: str = Field(min_length=2, max_length=240)
    description: str = Field(default="", max_length=20000)
    division: Literal["EA DIGITAL", "EA CREATIVE", "EA AI STUDIO", "EA GAMES & INTERACTIVE", "EA NFT & DIGITAL COLLECTIBLES"]
    price_amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    status: ProductStatus = ProductStatus.draft

    @field_validator("currency")
    @classmethod
    def uppercase_currency(cls, value: str) -> str:
        value = value.upper()
        if not value.isalpha():
            raise ValueError("Currency must be a three-letter code")
        return value


class ProductPatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: str | None = Field(default=None, min_length=2, max_length=240)
    description: str | None = Field(default=None, max_length=20000)
    division: Literal["EA DIGITAL", "EA CREATIVE", "EA AI STUDIO", "EA GAMES & INTERACTIVE", "EA NFT & DIGITAL COLLECTIBLES"] | None = None
    price_amount: Decimal | None = Field(default=None, ge=0, max_digits=12, decimal_places=2)
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    status: ProductStatus | None = None


class ProductAdminView(ProductInput):
    id: int


def serialize(product: Product) -> ProductAdminView:
    return ProductAdminView(
        id=product.id,
        sku=product.sku,
        slug=product.slug,
        title=product.title,
        description=product.description,
        division=product.division,
        price_amount=Decimal(product.price_amount),
        currency=product.currency,
        status=product.status,
    )


@router.get("/products", response_model=list[ProductAdminView], dependencies=[Depends(require_admin)])
def list_products():
    if SessionLocal is None:
        raise HTTPException(status_code=503, detail="Database is unavailable")
    with SessionLocal() as session:
        products = session.scalars(select(Product).order_by(Product.created_at.desc()).limit(200)).all()
        return [serialize(product) for product in products]


@router.post("/products", response_model=ProductAdminView, status_code=201, dependencies=[Depends(require_admin)])
def create_product(payload: ProductInput):
    if SessionLocal is None:
        raise HTTPException(status_code=503, detail="Database is unavailable")
    if payload.status == ProductStatus.active:
        raise HTTPException(status_code=422, detail="New products must be created as drafts; publish after QA")
    with SessionLocal() as session:
        product = Product(**payload.model_dump())
        session.add(product)
        try:
            session.commit()
            session.refresh(product)
        except IntegrityError:
            session.rollback()
            raise HTTPException(status_code=409, detail="SKU or slug already exists")
        return serialize(product)


@router.patch("/products/{product_id}", response_model=ProductAdminView, dependencies=[Depends(require_admin)])
def update_product(product_id: int, payload: ProductPatch):
    if SessionLocal is None:
        raise HTTPException(status_code=503, detail="Database is unavailable")
    changes = payload.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=422, detail="No product changes supplied")
    if any(value is None for value in changes.values()):
        raise HTTPException(status_code=422, detail="Null values are not valid product updates")
    if changes.get("status") == ProductStatus.active:
        raise HTTPException(
            status_code=422,
            detail="Product activation is disabled until the release-approval workflow is implemented",
        )
    if "currency" in changes:
        changes["currency"] = changes["currency"].upper()
        if not changes["currency"].isalpha():
            raise HTTPException(status_code=422, detail="Currency must be a three-letter code")
    with SessionLocal() as session:
        product = session.get(Product, product_id)
        if product is None:
            raise HTTPException(status_code=404, detail="Product not found")
        for field, value in changes.items():
            setattr(product, field, value)
        try:
            session.commit()
            session.refresh(product)
        except IntegrityError:
            session.rollback()
            raise HTTPException(status_code=409, detail="Product update conflicts with stored data")
        return serialize(product)
