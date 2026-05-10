"""Forecasting-domain Pydantic schemas."""
from datetime import datetime
from typing import List
from pydantic import BaseModel


class ForecastItem(BaseModel):
    date: datetime
    predicted_quantity: float
    mape: float


class ForecastResponse(BaseModel):
    product_id: int
    forecast_items: List[ForecastItem]
    granularity: str

    class Config:
        orm_mode = True
