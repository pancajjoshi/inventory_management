"""BI Analytics-domain SQLAlchemy models."""
from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.db import Base


class BIAnalyticsKPI(Base):
    __tablename__ = "bi_analytics_kpis"
    id = Column(Integer, primary_key=True, index=True)
    kpi_name = Column(String, nullable=False)
    kpi_value = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    location_id = Column(Integer)
    product_category = Column(String)
