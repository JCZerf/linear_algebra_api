from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from contextlib import asynccontextmanager

from .api.v1 import status as status_router
from .api.v1 import linear as linear_router
from .core.config import settings
from fastapi.exceptions import RequestValidationError
from fastapi import Request
from .core.errors import APIError, api_error_response
from fastapi.responses import JSONResponse

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Linear Algebra API")
    try:
        yield
    finally:
        logger.info("Shutting down Linear Algebra API")


app = FastAPI(
    title="Linear Algebra API",
    version=settings.VERSION,
    description="API para operações de álgebra linear.",
    lifespan=lifespan,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(status_router.router, prefix="")
app.include_router(linear_router.router, prefix="/v1")
# compatibility alias to support README expectation `/api/v1`
app.include_router(linear_router.router, prefix="/api/v1")


@app.exception_handler(APIError)
async def api_error_handler(request: Request, exc: APIError):
    return api_error_response(exc)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    body = {"error": "Validation error", "code": "VALIDATION_ERROR", "details": exc.errors()}
    return JSONResponse(status_code=422, content=body)
