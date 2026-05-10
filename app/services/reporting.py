"""Reporting business logic."""
import logging
from datetime import datetime, timedelta
from typing import List, Optional, Tuple

logger = logging.getLogger(__name__)


async def generate_sales_trend_report(db, start_date, end_date, location_id=None, category=None):
    data, cur = [], start_date
    while cur <= end_date:
        data.append({"date": cur, "revenue": float(1000 + hash(cur.strftime("%Y%m%d")) % 500), "units_sold": 50 + hash(cur.strftime("%Y%m%d") + "u") % 30})
        cur += timedelta(days=1)
    return {"title": f"Sales Trends ({start_date.date()} to {end_date.date()})", "data_points": data, "total_revenue": sum(p["revenue"] for p in data), "total_units_sold": sum(p["units_sold"] for p in data)}


async def generate_inventory_trend_report(db, start_date, end_date, location_id=None, category=None):
    data, cur = [], start_date
    while cur <= end_date:
        data.append({"date": cur, "total_inventory_value": float(5000 + hash(cur.strftime("%Y%m%d")) % 1000), "stockouts_count": 2 + hash(cur.strftime("%Y%m%d") + "s") % 5})
        cur += timedelta(days=1)
    avg = sum(p["total_inventory_value"] for p in data) / max(len(data), 1)
    return {"title": f"Inventory Trends ({start_date.date()} to {end_date.date()})", "data_points": data, "average_inventory_value": avg, "stockouts_percentage": sum(p["stockouts_count"] for p in data) / max(len(data), 1) * 100}


async def export_to_pdf(report_type, start_date, end_date, **_):
    return f"/exports/{report_type}_{start_date.strftime('%Y%m%d')}_{end_date.strftime('%Y%m%d')}.pdf"
