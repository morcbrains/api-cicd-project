from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_discount_endpoint_success():
    response = client.get("/discount?price=200&percent=25")
    assert response.status_code == 200
    assert response.json()["final_price"] == 150.0

def test_discount_endpoint_bad_request():
    response = client.get("/discount?price=-5&percent=10")
    assert response.status_code == 400