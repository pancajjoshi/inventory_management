"""Inventory-domain SQLAlchemy models (canonical source of truth for all inventory tables)."""
from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Index, Integer, String
from sqlalchemy.orm import relationship
from app.db import Base


class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    __table_args__ = (Index("idx_roles_name", "name"),)


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    category = Column(String)
    unit_price = Column(Float)
    reorder_point = Column(Integer, default=10)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    inventory_items = relationship("Inventory", back_populates="product")
    sales_data = relationship("SalesData", back_populates="product")
    __table_args__ = (Index("idx_products_sku", "sku"), Index("idx_products_category", "category"))


class Location(Base):
    __tablename__ = "locations"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(String)
    city = Column(String)
    state = Column(String)
    country = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    inventory_items = relationship("Inventory", back_populates="location")
    sales_data = relationship("SalesData", back_populates="location")
    __table_args__ = (Index("idx_locations_name", "name"),)


class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    quantity = Column(Integer, default=0)
    reserved_quantity = Column(Integer, default=0)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    product = relationship("Product", back_populates="inventory_items")
    location = relationship("Location", back_populates="inventory_items")
    __table_args__ = (Index("idx_inventory_product_location", "product_id", "location_id"),)


class SalesData(Base):
    __tablename__ = "sales_data"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    quantity_sold = Column(Integer, nullable=False)
    sale_date = Column(DateTime, nullable=False)
    revenue = Column(Float)
    product = relationship("Product", back_populates="sales_data")
    location = relationship("Location", back_populates="sales_data")
    __table_args__ = (Index("idx_sales_data_product_date", "product_id", "sale_date"), Index("idx_sales_data_location_date", "location_id", "sale_date"))


class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    current_stock = Column(Integer, nullable=False)
    reorder_point = Column(Integer, nullable=False)
    alert_type = Column(String, nullable=False)
    severity = Column(String)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime)
    __table_args__ = (Index("idx_alerts_product_location", "product_id", "location_id"), Index("idx_alerts_created_at", "created_at"))


class InventoryTransaction(Base):
    __tablename__ = "inventory_transactions"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    user_id = Column(String, nullable=False)
    transaction_type = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    reason = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    __table_args__ = (Index("idx_inv_tx_product_date", "product_id", "created_at"),)
