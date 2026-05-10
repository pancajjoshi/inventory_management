"""Inventory-domain Pydantic schemas."""
from typing import List, Optional
from pydantic import BaseModel


class InventoryBase(BaseModel):
    product_id: int
    location_id: int
    quantity: int
    reserved_quantity: int


class InventoryCreate(InventoryBase):
    pass


class InventoryUpdate(BaseModel):
    quantity: int
    reserved_quantity: Optional[int] = None


class InventoryResponse(InventoryBase):
    id: int

    class Config:
        orm_mode = True


class SalesTransactionItem(BaseModel):
    product_id: int
    quantity: int
    unit_price: float


class SalesTransactionRequest(BaseModel):
    transaction_id: str
    location_id: int
    items: List[SalesTransactionItem]
    timestamp: str


class SalesTransactionResponse(BaseModel):
    transaction_id: str
    status: str
    message: str
