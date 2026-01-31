from typing import Any, Optional

from pydantic import BaseModel
from fastapi.responses import JSONResponse


class ErrorResponse(BaseModel):
    error: str
    code: Optional[str] = None
    details: Optional[Any] = None


class APIError(Exception):
    status_code: int = 400
    code: str = "API_ERROR"

    def __init__(self, message: str, code: Optional[str] = None, details: Any = None, status_code: Optional[int] = None):
        super().__init__(message)
        self.message = message
        if code:
            self.code = code
        self.details = details
        if status_code is not None:
            self.status_code = status_code


class BadRequestError(APIError):
    status_code = 400
    code = "BAD_REQUEST"


class MathError(BadRequestError):
    code = "MATH_ERROR"


def api_error_response(exc: APIError) -> JSONResponse:
    payload = ErrorResponse(error=exc.message, code=exc.code, details=exc.details).model_dump(exclude_none=True)
    return JSONResponse(status_code=exc.status_code, content=payload)
