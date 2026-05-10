import pytest
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from inventory_service.main import app
from app.models import inventory as models
from app.db import Base

# Create a test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

@pytest.fixture
def test_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture
def sample_data(test_db):
    # Create sample product
    product = models.Product(
        id=1,
        sku="TEST001",
        name="Test Product",
        category="Test Category",
        unit_price=10.0
    )
    test_db.add(product)
    
    # Create sample location
    location = models.Location(
        id=1,
        name="Test Location",
        address="123 Test St",
        capacity=1000
    )
    test_db.add(location)
    
    # Create inventory record
    inventory = models.Inventory(
        product_id=1,
        location_id=1,
        quantity=50,
        reserved_quantity=0
    )
    test_db.add(inventory)
    
    test_db.commit()
    return {"product": product, "location": location, "inventory": inventory}

@patch('inventory_service.transactions._publish_low_stock_events')
def test_create_sales_transaction_success(mock_publish, client, test_db, sample_data):
    mock_publish.return_value = None
    
    transaction_data = {
        "transaction_id": "txn_001",
        "location_id": 1,
        "items": [
            {
                "product_id": 1,
                "quantity": 5,
                "unit_price": 10.0
            }
        ]
    }
    
    response = client.post("/transactions/sales", json=transaction_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["transaction_id"] == "txn_001"
    assert data["status"] == "success"
    
    # Check that inventory was updated
    inventory = test_db.query(models.Inventory).filter(
        models.Inventory.product_id == 1,
        models.Inventory.location_id == 1
    ).first()
    
    assert inventory.quantity == 45  # 50 - 5
    
    # Check that transaction was recorded
    transaction = test_db.query(models.SalesTransaction).filter(
        models.SalesTransaction.transaction_id == "txn_001"
    ).first()
    
    assert transaction is not None
    assert transaction.location_id == 1

@patch('inventory_service.transactions._publish_low_stock_events')
def test_create_sales_transaction_idempotency(mock_publish, client, test_db, sample_data):
    mock_publish.return_value = None
    
    transaction_data = {
        "transaction_id": "txn_002",
        "location_id": 1,
        "items": [
            {
                "product_id": 1,
                "quantity": 3,
                "unit_price": 10.0
            }
        ]
    }
    
    # First request
    response1 = client.post("/transactions/sales", json=transaction_data)
    assert response1.status_code == 200
    
    # Second request with same transaction_id (idempotency check)
    response2 = client.post("/transactions/sales", json=transaction_data)
    
    assert response2.status_code == 200
    data1 = response1.json()
    data2 = response2.json()
    
    assert data1["transaction_id"] == data2["transaction_id"]
    assert data2["message"] == "Transaction already processed"
    
    # Inventory should only be reduced once
    inventory = test_db.query(models.Inventory).filter(
        models.Inventory.product_id == 1,
        models.Inventory.location_id == 1
    ).first()
    
    assert inventory.quantity == 47  # 50 - 3 (not 50 - 3 - 3)

@patch('inventory_service.transactions._publish_low_stock_events')
def test_create_sales_transaction_insufficient_inventory(mock_publish, client, test_db, sample_data):
    mock_publish.return_value = None
    
    transaction_data = {
        "transaction_id": "txn_003",
        "location_id": 1,
        "items": [
            {
                "product_id": 1,
                "quantity": 100,  # More than available (50)
                "unit_price": 10.0
            }
        ]
    }
    
    response = client.post("/transactions/sales", json=transaction_data)
    
    assert response.status_code == 400
    assert "Insufficient inventory" in response.json()["detail"]
    
    # Inventory should remain unchanged
    inventory = test_db.query(models.Inventory).filter(
        models.Inventory.product_id == 1,
        models.Inventory.location_id == 1
    ).first()
    
    assert inventory.quantity == 50

@patch('inventory_service.transactions._publish_low_stock_events')
def test_create_sales_transaction_nonexistent_product(mock_publish, client, test_db, sample_data):
    mock_publish.return_value = None
    
    transaction_data = {
        "transaction_id": "txn_004",
        "location_id": 1,
        "items": [
            {
                "product_id": 999,  # Non-existent product
                "quantity": 5,
                "unit_price": 10.0
            }
        ]
    }
    
    response = client.post("/transactions/sales", json=transaction_data)
    
    assert response.status_code == 404
    assert "Inventory record not found" in response.json()["detail"]
