"""Alerting-domain Pydantic schemas."""
from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel


class AlertChannel(str, Enum):
    EMAIL = "email"
    SMS = "sms"
    IN_APP = "in_app"


class AlertCreate(BaseModel):
    id: str
    product_id: int
    location_id: int
    current_stock: int
    reorder_point: int
    timestamp: datetime
    channels: List[AlertChannel]
    message: Optional[str] = None


class AlertResponse(AlertCreate):
    class Config:
        orm_mode = True
