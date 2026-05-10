"""BI Analytics router."""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.bi_analytics import BIAnalyticsKPI
from app.schemas.bi_analytics import KPIBase, KPIResponse

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.get("/kpi/{kpi_name}", response_model=KPIResponse)
def get_kpi(kpi_name: str, db: Session = Depends(get_db)):
    kpi = db.query(BIAnalyticsKPI).filter(BIAnalyticsKPI.kpi_name == kpi_name).first()
    if not kpi:
        raise HTTPException(status_code=404, detail="KPI not found")
    return kpi


@router.post("/kpi/", response_model=KPIResponse)
def create_kpi(kpi: KPIBase, db: Session = Depends(get_db)):
    db_kpi = BIAnalyticsKPI(**kpi.dict())
    db.add(db_kpi); db.commit(); db.refresh(db_kpi)
    return db_kpi
