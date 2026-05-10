"""Alerting router."""
import logging
from fastapi import APIRouter, BackgroundTasks
from app.schemas.alerting import AlertCreate
from app.services.alerting import check_low_stock_and_generate_alerts, send_alert_notification

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
async def health_check():
    return {"status": "ok"}


@router.post("/alerts/check-low-stock")
async def check_low_stock(background_tasks: BackgroundTasks):
    background_tasks.add_task(check_low_stock_and_generate_alerts)
    return {"message": "Low stock check initiated"}


@router.post("/alerts/send-notification")
async def send_notification(alert: AlertCreate, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_alert_notification, alert)
    return {"message": f"Notification for alert {alert.id} queued"}
