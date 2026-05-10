import pytest
from fastapi.testclient import TestClient
from reporting_service.main import app
from datetime import datetime

test_client = TestClient(app)

@pytest.fixture
def sample_date_range():
    return {
        "start_date": "2023-01-01T00:00:00",
        "end_date": "2023-01-31T23:59:59"
    }

def test_health_check():
    response = test_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_get_sales_trends(sample_date_range):
    response = test_client.get("/reports/sales-trends", params=sample_date_range)
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    assert "data_points" in data
    assert "total_revenue" in data
    assert "total_units_sold" in data

def test_get_inventory_trends(sample_date_range):
    response = test_client.get("/reports/inventory-trends", params=sample_date_range)
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    assert "data_points" in data
    assert "average_inventory_value" in data
    assert "stockouts_percentage" in data

def test_get_fast_slow_items():
    response = test_client.get("/reports/fast-slow-items", params={"period_days": 30})
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    if data:  # If there's data, check the structure
        item = data[0]
        assert "product_id" in item
        assert "product_name" in item
        assert "sku" in item
        assert "category" in item
        assert "sales_velocity" in item
        assert "classification" in item

def test_export_pdf_report(sample_date_range):
    params = {**sample_date_range, "report_type": "sales"}
    response = test_client.get("/reports/export/pdf", params=params)
    assert response.status_code == 200
    data = response.json()
    assert "file_path" in data
    assert data["format"] == "pdf"

def test_export_excel_report(sample_date_range):
    params = {**sample_date_range, "report_type": "inventory"}
    response = test_client.get("/reports/export/excel", params=params)
    assert response.status_code == 200
    data = response.json()
    assert "file_path" in data
    assert data["format"] == "excel"

def test_invalid_export_report_type():
    params = {
        "start_date": "2023-01-01T00:00:00",
        "end_date": "2023-01-31T23:59:59",
        "report_type": "invalid_type"
    }
    response = test_client.get("/reports/export/pdf", params=params)
    assert response.status_code == 422  # Validation error
