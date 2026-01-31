from pydantic import BaseModel, Field
from typing import List


class MatrixMultiplyRequest(BaseModel):
    a: List[List[float]] = Field(..., json_schema_extra={"example": [[1, 2], [3, 4]]})
    b: List[List[float]] = Field(..., json_schema_extra={"example": [[5, 6], [7, 8]]})


class MatrixMultiplyResponse(BaseModel):
    result: List[List[float]] = Field(..., json_schema_extra={"example": [[19, 22], [43, 50]]})


class MatrixRequest(BaseModel):
    a: List[List[float]] = Field(..., json_schema_extra={"example": [[1, 2], [3, 4]]})


class MatrixResponse(BaseModel):
    result: List[List[float]]


class ScalarResponse(BaseModel):
    value: float = Field(..., json_schema_extra={"example": 3.0})


class SystemRequest(BaseModel):
    A: List[List[float]] = Field(..., json_schema_extra={"example": [[2,1],[5,3]]})
    b: List[float] = Field(..., json_schema_extra={"example": [1,2]})


class SolutionResponse(BaseModel):
    x: List[float] = Field(..., json_schema_extra={"example": [1.0, 2.0]})


class VectorDotRequest(BaseModel):
    a: List[float] = Field(..., json_schema_extra={"example": [1, 3, -5]})
    b: List[float] = Field(..., json_schema_extra={"example": [4, -2, -1]})


class VectorDotResponse(BaseModel):
    dot: float = Field(..., json_schema_extra={"example": 3})


class VectorRequest(BaseModel):
    a: List[float] = Field(..., json_schema_extra={"example": [1, 2, 3]})
    b: List[float] = Field(..., json_schema_extra={"example": [4, 5, 6]})


class VectorResponse(BaseModel):
    result: List[float] = Field(..., json_schema_extra={"example": [5, 7, 9]})


class VectorScaleRequest(BaseModel):
    a: List[float] = Field(..., json_schema_extra={"example": [1, 2, 3]})
    k: float = Field(..., json_schema_extra={"example": 2.0})


class VectorSingleRequest(BaseModel):
    a: List[float] = Field(..., json_schema_extra={"example": [3, 4]})
