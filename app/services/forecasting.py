"""Forecasting business logic — demand prediction."""
import logging
from datetime import timedelta
from typing import Dict
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_percentage_error
from sqlalchemy.orm import Session
from app.models.inventory import SalesData

logger = logging.getLogger(__name__)
forecast_models: Dict[str, LinearRegression] = {}


def generate_forecast(db: Session, product_id: int, granularity: str) -> Dict:
    sales = db.query(SalesData).filter(SalesData.product_id == product_id).all()
    if len(sales) < 30:
        raise ValueError("Insufficient sales data for forecasting (need >= 30 records)")
    df = pd.DataFrame([{"date": s.sale_date, "quantity": s.quantity_sold} for s in sales]).set_index("date")
    freq_map = {"daily": "D", "weekly": "W", "monthly": "M"}
    freq = freq_map.get(granularity)
    if not freq:
        raise ValueError("Invalid granularity. Must be daily, weekly, or monthly")
    df = df.resample(freq).sum().fillna(0)
    key = f"{product_id}_{granularity}"
    if key not in forecast_models:
        df2 = df.copy()
        df2["d"] = (df2.index - df2.index.min()).days
        df2["dow"] = df2.index.dayofweek
        df2["mon"] = df2.index.month
        m = LinearRegression()
        m.fit(df2[["d", "dow", "mon"]], df2["quantity"])
        forecast_models[key] = m
    model = forecast_models[key]
    periods = {"daily": 30, "weekly": 12, "monthly": 6}[granularity]
    forecast_dates = pd.date_range(start=df.index.max() + timedelta(days=1), periods=periods, freq=freq)
    feats = pd.DataFrame(index=forecast_dates)
    feats["d"] = (feats.index - df.index.min()).days
    feats["dow"] = feats.index.dayofweek
    feats["mon"] = feats.index.month
    preds = model.predict(feats[["d", "dow", "mon"]])
    df3 = df.copy()
    df3["d"] = (df3.index - df3.index.min()).days; df3["dow"] = df3.index.dayofweek; df3["mon"] = df3.index.month
    mape = mean_absolute_percentage_error(df3["quantity"], model.predict(df3[["d", "dow", "mon"]]))
    return {"product_id": product_id, "granularity": granularity, "forecast_items": [{"date": d.isoformat(), "predicted_quantity": float(p), "mape": float(mape)} for d, p in zip(forecast_dates, preds)]}


def retrain_model(db: Session) -> None:
    global forecast_models
    forecast_models = {}
    logger.info("Forecast models cleared; will retrain on next request")
