"""Replenishment Pydantic schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ReplenishmentOrderBase(BaseModel):
    product_id: int
    location_id: int
    quantity: int
    status: str
    priority: Optional[str] = None
    suggested_by: Optional[str] = None


class ReplenishmentOrderCreate(ReplenishmentOrderBase):
    pass


class ReplenishmentOrderUpdate(BaseModel):
    status: Optional[str] = None
    approved_at: Optional[datetime] = None
    fulfilled_at: Optional[datetime] = None


class ReplenishmentOrderResponse(ReplenishmentOrderBase):
    id: int
    created_at: datetime
    approved_at: Optional[datetime] = None
    fulfilled_at: Optional[datetime] = None

    class Config:
        orm_mode = True
