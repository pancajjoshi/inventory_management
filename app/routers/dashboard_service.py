"""Dashboard router — real-time WebSocket stock updates."""
import json, logging, uuid
from typing import Dict
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()
logger = logging.getLogger(__name__)
connected_clients: Dict[str, WebSocket] = {}


@router.get("/health")
async def health_check():
    return {"status": "ok", "connected_clients": len(connected_clients)}


@router.websocket("/ws/stock-updates")
async def websocket_endpoint(websocket: WebSocket):
    cid = str(uuid.uuid4())
    await websocket.accept()
    connected_clients[cid] = websocket
    try:
        while True:
            location = await websocket.receive_text()
            await websocket.send_text(json.dumps({"location": location, "items": [
                {"sku": "ABC123", "name": "Product A", "quantity": 150, "threshold": 20},
                {"sku": "DEF456", "name": "Product B", "quantity": 8, "threshold": 15},
            ]}))
    except WebSocketDisconnect:
        connected_clients.pop(cid, None)
    except Exception as exc:
        logger.warning("WebSocket error %s: %s", cid, exc)
        connected_clients.pop(cid, None)
