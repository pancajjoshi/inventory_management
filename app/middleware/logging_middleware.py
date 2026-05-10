"""Request/response structured logging middleware."""
import logging, uuid
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        cid = str(uuid.uuid4())
        request.state.correlation_id = cid
        logger.info("request", extra={"correlation_id": cid, "method": request.method, "url": str(request.url)})
        try:
            response = await call_next(request)
            logger.info("response", extra={"correlation_id": cid, "status_code": response.status_code})
            return response
        except Exception as exc:
            logger.error("request_failed", extra={"correlation_id": cid, "exception": str(exc)}, exc_info=True)
            raise
