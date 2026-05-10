"""Reporting-domain SQLAlchemy models."""
from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String
from app.db import Base


class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    report_type = Column(String, nullable=False)
    generated_at = Column(DateTime, default=datetime.utcnow)
    file_path = Column(String)
    created_by = Column(String)
