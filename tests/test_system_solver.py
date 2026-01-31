from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_solve_system_unique():
    A = [[2, 1], [5, 3]]
    b = [1, 2]
    resp = client.post("/v1/system/solve", json={"A": A, "b": b})
    assert resp.status_code == 200
    x = resp.json()["x"]
    # verify Ax ~= b
    assert abs(A[0][0]*x[0] + A[0][1]*x[1] - b[0]) < 1e-6
    assert abs(A[1][0]*x[0] + A[1][1]*x[1] - b[1]) < 1e-6


def test_solve_system_singular():
    A = [[1, 2], [2, 4]]
    b = [3, 6]
    resp = client.post("/v1/system/solve", json={"A": A, "b": b})
    assert resp.status_code == 400
    data = resp.json()
    assert data.get("code") == "INFINITE_SOLUTIONS"


def test_solve_system_inconsistent():
    A = [[1, 2], [2, 4]]
    b = [3, 7]
    resp = client.post("/v1/system/solve", json={"A": A, "b": b})
    assert resp.status_code == 400
    data = resp.json()
    assert data.get("code") == "NO_SOLUTION"
