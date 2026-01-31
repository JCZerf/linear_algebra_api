from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_matrix_add_sub_transpose_trace():
    a = [[1, 2], [3, 4]]
    b = [[5, 6], [7, 8]]
    resp = client.post("/v1/matrix/add", json={"a": a, "b": b})
    assert resp.status_code == 200
    assert resp.json()["result"] == [[6, 8], [10, 12]]

    resp = client.post("/v1/matrix/subtract", json={"a": a, "b": b})
    assert resp.status_code == 200
    assert resp.json()["result"] == [[-4, -4], [-4, -4]]

    resp = client.post("/v1/matrix/transpose", json={"a": a})
    assert resp.status_code == 200
    assert resp.json()["result"] == [[1, 3], [2, 4]]

    resp = client.post("/v1/matrix/trace", json={"a": a})
    assert resp.status_code == 200
    assert resp.json()["value"] == 5


def test_matrix_determinant_and_inverse():
    a = [[4, 7], [2, 6]]
    # det = 4*6 - 7*2 = 10
    resp = client.post("/v1/matrix/determinant", json={"a": a})
    assert resp.status_code == 200
    assert abs(resp.json()["value"] - 10) < 1e-6

    resp = client.post("/v1/matrix/inverse", json={"a": a})
    assert resp.status_code == 200
    inv = resp.json()["result"]
    # inverse should be (1/10) * [[6, -7], [-2, 4]]
    assert abs(inv[0][0] - 0.6) < 1e-6
    assert abs(inv[0][1] + 0.7) < 1e-6
    assert abs(inv[1][0] + 0.2) < 1e-6
    assert abs(inv[1][1] - 0.4) < 1e-6


def test_inverse_singular():
    singular = [[1, 2], [2, 4]]
    resp = client.post("/v1/matrix/inverse", json={"a": singular})
    assert resp.status_code == 400
    data = resp.json()
    assert data.get("code") == "SINGULAR_MATRIX"
