from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/examples", tags=["examples"])


class EchoRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


class EchoResponse(BaseModel):
    message: str
    length: int


@router.post("/echo", response_model=EchoResponse)
def echo(payload: EchoRequest) -> EchoResponse:
    return EchoResponse(message=payload.message, length=len(payload.message))
