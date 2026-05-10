"""Replenishment router."""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.replenishment import ReplenishmentOrder
from app.schemas.replenishment import ReplenishmentOrderCreate, ReplenishmentOrderResponse, ReplenishmentOrderUpdate

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.get("/orders/", response_model=list[ReplenishmentOrderResponse])
def get_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(ReplenishmentOrder).offset(skip).limit(limit).all()


@router.get("/orders/{order_id}", response_model=ReplenishmentOrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    o = db.query(ReplenishmentOrder).filter(ReplenishmentOrder.id == order_id).first()
    if not o:
        raise HTTPException(status_code=404, detail="Order not found")
    return o


@router.post("/orders/", response_model=ReplenishmentOrderResponse)
def create_order(order: ReplenishmentOrderCreate, db: Session = Depends(get_db)):
    db_o = ReplenishmentOrder(**order.dict())
    db.add(db_o); db.commit(); db.refresh(db_o)
    return db_o


@router.put("/orders/{order_id}", response_model=ReplenishmentOrderResponse)
def update_order(order_id: int, payload: ReplenishmentOrderUpdate, db: Session = Depends(get_db)):
    db_o = db.query(ReplenishmentOrder).filter(ReplenishmentOrder.id == order_id).first()
    if not db_o:
        raise HTTPException(status_code=404, detail="Order not found")
    for k, v in payload.dict(exclude_unset=True).items():
        setattr(db_o, k, v)
    db.commit(); db.refresh(db_o)
    return db_o
