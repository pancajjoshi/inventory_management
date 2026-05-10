"""BI Analytics Pydantic schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class KPIBase(BaseModel):
    kpi_name: str
    kpi_value: float
    location_id: Optional[int] = None
    product_category: Optional[str] = None


class KPIResponse(KPIBase):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True
