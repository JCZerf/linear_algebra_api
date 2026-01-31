from fastapi import APIRouter
from ...models.status import StatusResponse
from ...core.config import settings
from ...core.errors import ErrorResponse

router = APIRouter()


@router.get("/", response_model=StatusResponse, responses={422: {"description": "Validation Error"}})
def root():
    return {"status": "API rodando", "version": settings.VERSION}


@router.get("/health", responses={422: {"description": "Validation Error"}})
def health():
    return {"ok": True}
