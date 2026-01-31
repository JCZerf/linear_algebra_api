from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_vector_add():
    a = [1, 2, 3]
    b = [4, 5, 6]
    resp = client.post("/v1/vector/add", json={"a": a, "b": b})
    assert resp.status_code == 200
    data = resp.json()
    assert data["result"] == [5, 7, 9]


def test_vector_subtract():
    a = [5, 6]
    b = [1, 2]
    resp = client.post("/v1/vector/subtract", json={"a": a, "b": b})
    assert resp.status_code == 200
    assert resp.json()["result"] == [4, 4]


def test_vector_norm():
    resp = client.post("/v1/vector/norm", json={"a": [3, 4]})
    assert resp.status_code == 200
    assert resp.json()["value"] == 5.0


def test_vector_scale():
    resp = client.post("/v1/vector/scale", json={"a": [1, 2, 3], "k": 2})
    assert resp.status_code == 200
    assert resp.json()["result"] == [2, 4, 6]


def test_vector_add_dimension_mismatch():
    resp = client.post("/v1/vector/add", json={"a": [1, 2], "b": [1]})
    assert resp.status_code == 400
    data = resp.json()
    assert data.get("code") == "DIMENSION_MISMATCH"


def test_vector_norm_empty():
    resp = client.post("/v1/vector/norm", json={"a": []})
    assert resp.status_code == 400
    assert resp.json().get("code") == "EMPTY_VECTOR"


def test_vector_scale_invalid_factor():
    resp = client.post("/v1/vector/scale", json={"a": [1, 2], "k": "not-a-number"})
    # invalid type for `k` triggers request validation -> 422
    assert resp.status_code == 422
    assert resp.json().get("code") == "VALIDATION_ERROR"
