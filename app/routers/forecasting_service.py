"""Forecasting router."""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.services.forecasting import generate_forecast, retrain_model

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.get("/forecast/{product_id}")
def get_forecast(product_id: int, granularity: str = "daily", db: Session = Depends(get_db)):
    try:
        return generate_forecast(db, product_id, granularity)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception:
        logger.exception("Forecast error for product %s", product_id)
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/model/retrain")
def retrain(db: Session = Depends(get_db)):
    try:
        retrain_model(db)
        return {"status": "Model retrained successfully"}
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to retrain model")
