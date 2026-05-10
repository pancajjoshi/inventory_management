"""Shared Redis cache utilities."""
import json, logging
from typing import Any, Dict, Optional
import redis
from app.config import settings

logger = logging.getLogger(__name__)
_client: Optional[redis.Redis] = None


def _get_client() -> redis.Redis:
    global _client
    if _client is None:
        _client = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=settings.REDIS_DB, password=settings.REDIS_PASSWORD or None, decode_responses=True)
    return _client


def get_stock_level(product_id: str, location_id: str) -> Optional[Dict[str, Any]]:
    try:
        raw = _get_client().get(f"stock:{product_id}:{location_id}")
        return json.loads(raw) if raw else None
    except Exception as e:
        logger.error("Cache get error: %s", e)
        return None


def set_stock_level(product_id: str, location_id: str, data: Dict[str, Any], expiry: int = 300) -> bool:
    try:
        _get_client().setex(f"stock:{product_id}:{location_id}", expiry, json.dumps(data))
        return True
    except Exception as e:
        logger.error("Cache set error: %s", e)
        return False


def invalidate_stock_level(product_id: str, location_id: str) -> bool:
    try:
        return _get_client().delete(f"stock:{product_id}:{location_id}") > 0
    except Exception as e:
        logger.error("Cache invalidate error: %s", e)
        return False
