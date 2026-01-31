from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_matrix_multiply():
    a = [[1, 2], [3, 4]]
    b = [[5, 6], [7, 8]]
    resp = client.post("/v1/matrix/multiply", json={"a": a, "b": b})
    assert resp.status_code == 200
    data = resp.json()
    assert data["result"] == [[19, 22], [43, 50]]


def test_vector_dot():
    a = [1, 3, -5]
    b = [4, -2, -1]
    resp = client.post("/v1/vector/dot", json={"a": a, "b": b})
    assert resp.status_code == 200
    data = resp.json()
    assert data["dot"] == 3
