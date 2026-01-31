from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_matrix_multiply_dimension_mismatch():
    a = [[1, 2]]  # 1x2
    b = [[1, 2], [3, 4], [5, 6]]  # 3x2 -> b_rows=3, a_cols=2 -> mismatch
    resp = client.post("/v1/matrix/multiply", json={"a": a, "b": b})
    assert resp.status_code == 400
    data = resp.json()
    assert "error" in data
    assert data.get("code") == "DIMENSION_MISMATCH"


def test_vector_dot_length_mismatch():
    a = [1, 2]
    b = [1]
    resp = client.post("/v1/vector/dot", json={"a": a, "b": b})
    assert resp.status_code == 400
    data = resp.json()
    assert "error" in data
    assert data.get("code") == "DIMENSION_MISMATCH"
