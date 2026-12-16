from decimal import Decimal

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy import func, select

from app.db import SessionLocal
from app.models import Product, ProductStatus

router = APIRouter(prefix="/api/v1", tags=["catalog"])


class CatalogProduct(BaseModel):
    sku: str
    slug: str
    title: str
    description: str
    division: str
    price_amount: str
    currency: str


class CatalogResponse(BaseModel):
    items: list[CatalogProduct]
    total: int
    limit: int
    offset: int


@router.get("/catalog", response_model=CatalogResponse)
def get_catalog(
    limit: int = Query(default=24, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if SessionLocal is None:
        raise HTTPException(status_code=503, detail="Catalogue database is not connected")

    with SessionLocal() as session:
        base_query = select(Product).where(Product.status == ProductStatus.active)
        total = session.scalar(select(func.count()).select_from(base_query.subquery())) or 0
        products = session.scalars(
            base_query.order_by(Product.title.asc()).limit(limit).offset(offset)
        ).all()

        items = [
            CatalogProduct(
                sku=item.sku,
                slug=item.slug,
                title=item.title,
                description=item.description,
                division=item.division,
                price_amount=format(Decimal(item.price_amount), "f"),
                currency=item.currency,
            )
            for item in products
        ]

    return CatalogResponse(items=items, total=total, limit=limit, offset=offset)
