from pydantic import BaseModel, Field


class StatusResponse(BaseModel):
    status: str = Field(..., json_schema_extra={"example": "API rodando"})
    version: str = Field(..., json_schema_extra={"example": "1.0.0"})
