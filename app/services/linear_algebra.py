from typing import List, Tuple
from copy import deepcopy
import math

from ..core.errors import BadRequestError, MathError


NumberMatrix = List[List[float]]


def _validate_rectangular(m: NumberMatrix) -> Tuple[int, int]:
    if not m or not all(isinstance(row, list) and row for row in m):
        raise BadRequestError("Matrix must be a non-empty 2D list", code="EMPTY_MATRIX")
    cols = len(m[0])
    for row in m:
        if len(row) != cols:
            raise BadRequestError("All rows must have the same length", code="INVALID_SHAPE")
    return len(m), cols


def add_matrices(a: NumberMatrix, b: NumberMatrix) -> NumberMatrix:
    a_rows, a_cols = _validate_rectangular(a)
    b_rows, b_cols = _validate_rectangular(b)
    if (a_rows, a_cols) != (b_rows, b_cols):
        raise BadRequestError("Matrices must have same shape for addition", code="DIMENSION_MISMATCH")
    return [[a[i][j] + b[i][j] for j in range(a_cols)] for i in range(a_rows)]


def sub_matrices(a: NumberMatrix, b: NumberMatrix) -> NumberMatrix:
    a_rows, a_cols = _validate_rectangular(a)
    b_rows, b_cols = _validate_rectangular(b)
    if (a_rows, a_cols) != (b_rows, b_cols):
        raise BadRequestError("Matrices must have same shape for subtraction", code="DIMENSION_MISMATCH")
    return [[a[i][j] - b[i][j] for j in range(a_cols)] for i in range(a_rows)]


def vector_add(a: List[float], b: List[float]) -> List[float]:
    if not isinstance(a, list) or not isinstance(b, list):
        raise BadRequestError("Vectors must be lists", code="INVALID_SHAPE")
    if len(a) != len(b):
        raise BadRequestError("Vectors must have the same length", code="DIMENSION_MISMATCH")
    return [float(x) + float(y) for x, y in zip(a, b)]


def vector_sub(a: List[float], b: List[float]) -> List[float]:
    if not isinstance(a, list) or not isinstance(b, list):
        raise BadRequestError("Vectors must be lists", code="INVALID_SHAPE")
    if len(a) != len(b):
        raise BadRequestError("Vectors must have the same length", code="DIMENSION_MISMATCH")
    return [float(x) - float(y) for x, y in zip(a, b)]


def vector_norm(a: List[float]) -> float:
    if not isinstance(a, list) or not a:
        raise BadRequestError("Vector must be a non-empty list", code="EMPTY_VECTOR")
    return math.sqrt(sum((float(x) ** 2) for x in a))


def vector_scale(a: List[float], k: float) -> List[float]:
    if not isinstance(a, list):
        raise BadRequestError("Vector must be a list", code="INVALID_SHAPE")
    try:
        factor = float(k)
    except Exception:
        raise BadRequestError("Scale factor must be a number", code="INVALID_SCALE")
    return [float(x) * factor for x in a]


def transpose_matrix(a: NumberMatrix) -> NumberMatrix:
    a_rows, a_cols = _validate_rectangular(a)
    return [[a[i][j] for i in range(a_rows)] for j in range(a_cols)]


def trace_matrix(a: NumberMatrix) -> float:
    n, m = _validate_rectangular(a)
    if n != m:
        raise BadRequestError("Trace is defined only for square matrices", code="NOT_SQUARE")
    return sum(float(a[i][i]) for i in range(n))


def determinant(a: NumberMatrix) -> float:
    n, m = _validate_rectangular(a)
    if n != m:
        raise BadRequestError("Determinant is defined only for square matrices", code="NOT_SQUARE")
    mat = deepcopy(a)
    # convert to floats
    mat = [[float(x) for x in row] for row in mat]
    det = 1.0
    n = len(mat)
    for i in range(n):
        # find pivot
        pivot = i
        while pivot < n and abs(mat[pivot][i]) < 1e-12:
            pivot += 1
        if pivot == n:
            return 0.0
        if pivot != i:
            mat[i], mat[pivot] = mat[pivot], mat[i]
            det *= -1
        det *= mat[i][i]
        # eliminate below
        for j in range(i + 1, n):
            if mat[i][i] == 0:
                continue
            factor = mat[j][i] / mat[i][i]
            for k in range(i, n):
                mat[j][k] -= factor * mat[i][k]
    return det


def inverse(a: NumberMatrix) -> NumberMatrix:
    n, m = _validate_rectangular(a)
    if n != m:
        raise BadRequestError("Inverse is defined only for square matrices", code="NOT_SQUARE")
    # create augmented matrix [A | I]
    mat = [[float(x) for x in row] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(deepcopy(a))]
    N = n
    # forward elimination with partial pivoting
    for i in range(N):
        # pivot
        pivot = i
        maxval = abs(mat[i][i])
        for r in range(i + 1, N):
            if abs(mat[r][i]) > maxval:
                maxval = abs(mat[r][i])
                pivot = r
        if abs(mat[pivot][i]) < 1e-12:
            raise MathError("Matrix is singular and cannot be inverted", code="SINGULAR_MATRIX")
        if pivot != i:
            mat[i], mat[pivot] = mat[pivot], mat[i]
        # normalize row
        diag = mat[i][i]
        for k in range(2 * N):
            mat[i][k] /= diag
        # eliminate other rows
        for r in range(N):
            if r == i:
                continue
            factor = mat[r][i]
            if factor == 0:
                continue
            for k in range(2 * N):
                mat[r][k] -= factor * mat[i][k]
    # extract right half
    inv = [[mat[i][j] for j in range(N, 2 * N)] for i in range(N)]
    return inv


def solve_system(a: NumberMatrix, b: List[float]) -> List[float]:
    # Solve Ax = b with Gaussian elimination + partial pivoting
    n, m = _validate_rectangular(a)
    if n != m:
        raise BadRequestError("System matrix A must be square", code="NOT_SQUARE")
    if len(b) != n:
        raise BadRequestError("Right-hand side vector b must have same length as A", code="DIMENSION_MISMATCH")

    # build augmented matrix
    mat = [[float(a[i][j]) for j in range(n)] + [float(b[i])] for i in range(n)]

    tol = 1e-12
    row = 0
    # forward elimination with possible free columns
    for col in range(n):
        # find pivot
        pivot = row
        maxval = 0.0
        for r in range(row, n):
            if abs(mat[r][col]) > maxval:
                maxval = abs(mat[r][col])
                pivot = r
        if maxval < tol:
            # no pivot in this column -> free variable
            continue
        # swap
        if pivot != row:
            mat[row], mat[pivot] = mat[pivot], mat[row]
        # normalize pivot row
        diag = mat[row][col]
        for k in range(col, n + 1):
            mat[row][k] /= diag
        # eliminate below
        for r in range(row + 1, n):
            factor = mat[r][col]
            if factor == 0:
                continue
            for k in range(col, n + 1):
                mat[r][k] -= factor * mat[row][k]
        row += 1
        if row == n:
            break

    rankA = 0
    rankAug = 0
    for r in range(n):
        row_coeff_nonzero = any(abs(mat[r][c]) > tol for c in range(n))
        rhs_nonzero = abs(mat[r][n]) > tol
        if row_coeff_nonzero:
            rankA += 1
        if row_coeff_nonzero or rhs_nonzero:
            rankAug += 1

    if rankA < rankAug:
        # inconsistent -> no solution
        raise MathError("System has no solution", code="NO_SOLUTION")

    if rankA < n:
        # infinite solutions (consistent but rank < n)
        raise MathError("System has infinitely many solutions", code="INFINITE_SOLUTIONS")

    # unique solution: do back substitution on upper-triangular-like matrix
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        # find first non-zero coefficient in row i
        lead = None
        for j in range(n):
            if abs(mat[i][j]) > tol:
                lead = j
                break
        if lead is None:
            # shouldn't happen for full rank
            x[i] = 0.0
            continue
        s = mat[i][n]
        for j in range(lead + 1, n):
            s -= mat[i][j] * x[j]
        x[lead] = s / mat[i][lead]
    return x
