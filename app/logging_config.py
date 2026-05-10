"""Shared structured logging with correlation-ID support."""
import json, logging, os, uuid
from typing import Optional


class CorrelationIdFilter(logging.Filter):
    def __init__(self, name=""):
        super().__init__(name)
        self.correlation_id: Optional[str] = None

    def filter(self, record):
        record.correlation_id = getattr(self, "correlation_id", "N/A")
        return True


class StructuredFormatter(logging.Formatter):
    _SKIP = frozenset(["name","msg","args","levelname","levelno","pathname","filename","module","lineno","funcName","created","msecs","relativeCreated","thread","threadName","processName","process","correlation_id","exc_info","exc_text","stack_info","getMessage"])

    def format(self, record):
        entry = {"timestamp": self.formatTime(record), "level": record.levelname, "logger": record.name, "message": record.getMessage(), "correlation_id": getattr(record, "correlation_id", "N/A")}
        if record.exc_info:
            entry["exception"] = self.formatException(record.exc_info)
        return json.dumps(entry)


def setup_logging():
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    root = logging.getLogger()
    root.setLevel(log_level)
    for h in root.handlers[:]:
        root.removeHandler(h)
    handler = logging.StreamHandler()
    handler.setLevel(log_level)
    handler.setFormatter(StructuredFormatter())
    handler.addFilter(CorrelationIdFilter())
    root.addHandler(handler)


setup_logging()
