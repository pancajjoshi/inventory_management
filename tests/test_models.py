import pytest
from app.models.auth import User, Role, Product, Location, Inventory, SalesData, Alert, ReplenishmentOrder


def test_user_model():
    user = User(id="123", email="test@example.com", name="Test User", role="admin")
    assert user.id == "123"
    assert user.email == "test@example.com"
    assert user.name == "Test User"
    assert user.role == "admin"


def test_role_model():
    role = Role(id=1, name="admin", permissions=["read", "write", "delete"])
    assert role.id == 1
    assert role.name == "admin"
    assert role.permissions == ["read", "write", "delete"]


def test_product_model():
    product = Product(id=1, sku="SKU123", name="Test Product", description="A test product", category="Test Category", unit_price=9.99)
    assert product.id == 1
    assert product.sku == "SKU123"
    assert product.name == "Test Product"
    assert product.description == "A test product"
    assert product.category == "Test Category"
    assert product.unit_price == 9.99


def test_location_model():
    location = Location(id=1, name="Warehouse A", address="123 Main St", capacity=1000)
    assert location.id == 1
    assert location.name == "Warehouse A"
    assert location.address == "123 Main St"
    assert location.capacity == 1000


def test_inventory_model():
    inventory = Inventory(id=1, product_id=1, location_id=1, quantity=100, reserved_quantity=10, last_updated="2023-01-01T00:00:00Z")
    assert inventory.id == 1
    assert inventory.product_id == 1
    assert inventory.location_id == 1
    assert inventory.quantity == 100
    assert inventory.reserved_quantity == 10
    assert inventory.last_updated == "2023-01-01T00:00:00Z"


def test_sales_data_model():
    sales_data = SalesData(id=1, product_id=1, location_id=1, quantity_sold=50, sale_date="2023-01-01", revenue=499.50)
    assert sales_data.id == 1
    assert sales_data.product_id == 1
    assert sales_data.location_id == 1
    assert sales_data.quantity_sold == 50
    assert sales_data.sale_date == "2023-01-01"
    assert sales_data.revenue == 499.50


def test_alert_model():
    alert = Alert(id=1, product_id=1, location_id=1, alert_type="low_stock", threshold=10, current_value=5, created_at="2023-01-01T00:00:00Z", resolved=False)
    assert alert.id == 1
    assert alert.product_id == 1
    assert alert.location_id == 1
    assert alert.alert_type == "low_stock"
    assert alert.threshold == 10
    assert alert.current_value == 5
    assert alert.created_at == "2023-01-01T00:00:00Z"
    assert alert.resolved == False


def test_replenishment_order_model():
    order = ReplenishmentOrder(id=1, product_id=1, location_id=1, quantity=100, status="pending", created_at="2023-01-01T00:00:00Z", updated_at="2023-01-01T00:00:00Z")
    assert order.id == 1
    assert order.product_id == 1
    assert order.location_id == 1
    assert order.quantity == 100
    assert order.status == "pending"
    assert order.created_at == "2023-01-01T00:00:00Z"
    assert order.updated_at == "2023-01-01T00:00:00Z"
