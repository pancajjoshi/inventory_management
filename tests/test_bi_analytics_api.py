import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from bi_analytics_api.main import app
from app.models import bi_analytics as models

client = TestClient(app)

@pytest.fixture
def mock_db_session():
    with patch('bi_analytics_api.database.SessionLocal') as mock_session:
        yield mock_session

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

@patch('bi_analytics_api.auth.verify_analytics_role')
@patch('bi_analytics_api.database.SessionLocal')
def test_get_inventory_kpis_success(mock_db_session, mock_verify_role):
    # Mock role verification
    mock_verify_role.return_value = None
    
    # Mock database response
    mock_kpi = models.InventoryKPI(
        id=1,
        product_id=100,
        product_name="Test Product",
        category="Electronics",
        current_stock=50,
        reserved_stock=10,
        available_stock=40,
        stock_turnover_rate=2.5,
        days_of_supply=15.0
    )
    mock_db_session.return_value.query.return_value.offset.return_value.limit.return_value.all.return_value = [mock_kpi]
    
    # Make request
    response = client.get("/inventory-kpis", headers={"Authorization": "Bearer valid-token"})
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["product_name"] == "Test Product"

@patch('bi_analytics_api.auth.verify_analytics_role')
def test_get_inventory_kpis_unauthorized(mock_verify_role):
    # Mock role verification to fail
    mock_verify_role.side_effect = HTTPException(status_code=403, detail="Insufficient permissions")
    
    # Make request
    response = client.get("/inventory-kpis", headers={"Authorization": "Bearer invalid-token"})
    
    # Assertions
    assert response.status_code == 403

@patch('bi_analytics_api.auth.verify_analytics_role')
@patch('bi_analytics_api.database.SessionLocal')
def test_get_inventory_kpis_with_pagination(mock_db_session, mock_verify_role):
    # Mock role verification
    mock_verify_role.return_value = None
    
    # Mock database response
    mock_kpi = models.InventoryKPI(
        id=1,
        product_id=100,
        product_name="Test Product",
        category="Electronics",
        current_stock=50,
        reserved_stock=10,
        available_stock=40,
        stock_turnover_rate=2.5,
        days_of_supply=15.0
    )
    mock_db_session.return_value.query.return_value.offset.return_value.limit.return_value.all.return_value = [mock_kpi]
    
    # Make request with pagination
    response = client.get("/inventory-kpis?skip=10&limit=5", headers={"Authorization": "Bearer valid-token"})
    
    # Assertions
    assert response.status_code == 200
    # Verify the database was called with correct pagination parameters
    mock_db_session.return_value.query.return_value.offset.assert_called_with(10)
    mock_db_session.return_value.query.return_value.offset.return_value.limit.assert_called_with(5)
