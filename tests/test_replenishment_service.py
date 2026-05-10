import pytest
from fastapi.testclient import TestClient
from replenishment_service.replenishment import app

client = TestClient(app)

# Test health check endpoint
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# Test get replenishment suggestion
def test_get_replenishment_suggestion():
    product_id = "prod123"
    response = client.get(f"/suggestions/{product_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["product_id"] == product_id
    assert "recommended_quantity" in data
    assert "urgency" in data

# Test create replenishment order
def test_create_replenishment_order():
    order_data = {
        "product_id": "prod123",
        "quantity": 50
    }
    response = client.post("/orders/", json=order_data)
    assert response.status_code == 200
    data = response.json()
    assert data["product_id"] == order_data["product_id"]
    assert data["quantity"] == order_data["quantity"]
    assert "status" in data