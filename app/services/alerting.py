"""Alerting business logic."""
import logging, os
from datetime import datetime
from typing import List
from app.schemas.alerting import AlertChannel, AlertCreate

logger = logging.getLogger(__name__)


async def check_low_stock_and_generate_alerts() -> None:
    try:
        items = await get_low_stock_items()
        for item in items:
            alert = AlertCreate(
                id=f"alert_{int(datetime.now().timestamp())}",
                product_id=item["product_id"], location_id=item["location_id"],
                current_stock=item["current_stock"], reorder_point=item["reorder_point"],
                timestamp=datetime.now(), channels=[AlertChannel.IN_APP, AlertChannel.EMAIL, AlertChannel.SMS],
            )
            await send_alert_notification(alert)
        logger.info("Generated %d low-stock alerts", len(items))
    except Exception:
        logger.exception("Error in low-stock check")
        raise


async def get_low_stock_items() -> List[dict]:
    return [
        {"product_id": 123, "location_id": 456, "current_stock": 5, "reorder_point": 10},
        {"product_id": 789, "location_id": 123, "current_stock": 2, "reorder_point": 15},
    ]


async def send_alert_notification(alert: AlertCreate) -> None:
    for channel in alert.channels:
        logger.info("Notification sent via %s for alert %s", channel, alert.id)
