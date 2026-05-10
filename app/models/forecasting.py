"""Forecasting-domain SQLAlchemy models."""
from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from app.db import Base


class Forecast(Base):
    __tablename__ = "forecasts"
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    forecast_date = Column(DateTime, nullable=False)
    predicted_quantity = Column(Float, nullable=False)
    actual_quantity = Column(Float)
    mape = Column(Float)
    granularity = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
