"""Replenishment-domain SQLAlchemy models."""
from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from app.db import Base


class ReplenishmentOrder(Base):
    __tablename__ = "replenishment_orders"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    status = Column(String, nullable=False)
    priority = Column(String)
    suggested_by = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    approved_at = Column(DateTime)
    fulfilled_at = Column(DateTime)
