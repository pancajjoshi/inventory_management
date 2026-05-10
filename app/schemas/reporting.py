"""Reporting-domain Pydantic schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ReportBase(BaseModel):
    name: str
    description: Optional[str] = None
    report_type: str
    file_path: Optional[str] = None
    created_by: Optional[str] = None


class ReportCreate(ReportBase):
    pass


class ReportResponse(ReportBase):
    id: int
    generated_at: datetime

    class Config:
        orm_mode = True
