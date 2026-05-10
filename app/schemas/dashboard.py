"""Dashboard Pydantic schemas."""
from typing import List
from pydantic import BaseModel


class StockItem(BaseModel):
    sku: str
    name: str
    quantity: int
    threshold: int


class StockUpdate(BaseModel):
    location: str
    items: List[StockItem]
