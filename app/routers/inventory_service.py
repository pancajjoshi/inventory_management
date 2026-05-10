"""Inventory router — stock levels with Redis caching."""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import cache
from app.db import get_db
from app.models.inventory import Inventory
from app.schemas.inventory import InventoryResponse, InventoryUpdate

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.get("/{product_id}/{location_id}", response_model=InventoryResponse)
def get_inventory(product_id: str, location_id: str, db: Session = Depends(get_db)):
    cached = cache.get_stock_level(product_id, location_id)
    if cached:
        return cached
    item = db.query(Inventory).filter(Inventory.product_id == int(product_id), Inventory.location_id == int(location_id)).first()
    if not item:
        raise HTTPException(status_code=404, detail="Inventory not found")
    result = {"id": item.id, "product_id": item.product_id, "location_id": item.location_id, "quantity": item.quantity, "reserved_quantity": item.reserved_quantity}
    cache.set_stock_level(product_id, location_id, result)
    return result


@router.put("/{product_id}/{location_id}", response_model=InventoryResponse)
def update_inventory(product_id: str, location_id: str, payload: InventoryUpdate, db: Session = Depends(get_db)):
    item = db.query(Inventory).filter(Inventory.product_id == int(product_id), Inventory.location_id == int(location_id)).first()
    if not item:
        raise HTTPException(status_code=404, detail="Inventory not found")
    item.quantity = payload.quantity
    if payload.reserved_quantity is not None:
        item.reserved_quantity = payload.reserved_quantity
    db.commit(); db.refresh(item)
    cache.invalidate_stock_level(product_id, location_id)
    return {"id": item.id, "product_id": item.product_id, "location_id": item.location_id, "quantity": item.quantity, "reserved_quantity": item.reserved_quantity}
