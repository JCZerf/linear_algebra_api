from fastapi import APIRouter
from typing import List

from ...models.linear import (
    MatrixMultiplyRequest,
    MatrixMultiplyResponse,
    VectorDotRequest,
    VectorDotResponse,
)
from ...models.linear import SystemRequest, SolutionResponse
from ...core.errors import BadRequestError, ErrorResponse
from ...models.linear import MatrixRequest, MatrixResponse, ScalarResponse
from ...services.linear_algebra import (
    add_matrices,
    sub_matrices,
    transpose_matrix,
    trace_matrix,
    determinant,
    inverse,
    solve_system,
)
from ...services.linear_algebra import vector_add, vector_sub, vector_norm, vector_scale
from ...models.linear import VectorRequest, VectorResponse, VectorScaleRequest, VectorSingleRequest

router = APIRouter()


@router.post(
    "/matrix/multiply",
    response_model=MatrixMultiplyResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_multiply(req: MatrixMultiplyRequest):
    a = req.a
    b = req.b

    if not a or not b:
        raise BadRequestError("Matrices must not be empty", code="EMPTY_MATRIX")

    # check dimensions
    a_rows = len(a)
    a_cols = len(a[0])
    b_rows = len(b)
    b_cols = len(b[0])

    if any(len(row) != a_cols for row in a):
        raise BadRequestError("All rows in matrix A must have same length", code="INVALID_SHAPE")
    if any(len(row) != b_cols for row in b):
        raise BadRequestError("All rows in matrix B must have same length", code="INVALID_SHAPE")

    if a_cols != b_rows:
        raise BadRequestError("A.columns must equal B.rows for multiplication", code="DIMENSION_MISMATCH")

    # multiply
    result: List[List[float]] = [
        [sum(a[i][k] * b[k][j] for k in range(a_cols)) for j in range(b_cols)]
        for i in range(a_rows)
    ]

    return MatrixMultiplyResponse(result=result)


@router.post(
    "/vector/dot",
    response_model=VectorDotResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def vector_dot(req: VectorDotRequest):
    a = req.a
    b = req.b

    if len(a) != len(b):
        raise BadRequestError("Vectors must have the same length", code="DIMENSION_MISMATCH")

    dot = sum(x * y for x, y in zip(a, b))
    return VectorDotResponse(dot=dot)



@router.post(
    "/vector/add",
    response_model=VectorResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def vector_add_endpoint(req: VectorRequest):
    res = vector_add(req.a, req.b)
    return VectorResponse(result=res)


@router.post(
    "/vector/subtract",
    response_model=VectorResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def vector_subtract_endpoint(req: VectorRequest):
    res = vector_sub(req.a, req.b)
    return VectorResponse(result=res)


@router.post(
    "/vector/norm",
    response_model=ScalarResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def vector_norm_endpoint(req: VectorSingleRequest):
    val = vector_norm(req.a)
    return ScalarResponse(value=val)


@router.post(
    "/vector/scale",
    response_model=VectorResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def vector_scale_endpoint(req: VectorScaleRequest):
    res = vector_scale(req.a, req.k)
    return VectorResponse(result=res)


@router.post(
    "/matrix/add",
    response_model=MatrixResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_add(req: MatrixMultiplyRequest):
    res = add_matrices(req.a, req.b)
    return MatrixResponse(result=res)


@router.post(
    "/matrix/subtract",
    response_model=MatrixResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_sub(req: MatrixMultiplyRequest):
    res = sub_matrices(req.a, req.b)
    return MatrixResponse(result=res)


@router.post(
    "/matrix/transpose",
    response_model=MatrixResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_transpose(req: MatrixRequest):
    res = transpose_matrix(req.a)
    return MatrixResponse(result=res)


@router.post(
    "/matrix/trace",
    response_model=ScalarResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_trace(req: MatrixRequest):
    val = trace_matrix(req.a)
    return ScalarResponse(value=val)


@router.post(
    "/matrix/determinant",
    response_model=ScalarResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_determinant(req: MatrixRequest):
    val = determinant(req.a)
    return ScalarResponse(value=val)


@router.post(
    "/matrix/inverse",
    response_model=MatrixResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def matrix_inverse(req: MatrixRequest):
    inv = inverse(req.a)
    return MatrixResponse(result=inv)


@router.post(
    "/system/solve",
    response_model=SolutionResponse,
    responses={400: {"model": ErrorResponse, "description": "Bad Request"}, 422: {"description": "Validation Error"}},
)
def solve_system_endpoint(req: SystemRequest):
    x = solve_system(req.A, req.b)
    return SolutionResponse(x=x)
