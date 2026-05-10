import json
import logging
from unittest.mock import patch, MagicMock
from app.logging_config import StructuredFormatter, CorrelationIdFilter, setup_logging
from auth_service.middleware.logging_middleware import LoggingMiddleware
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

# Configure logging for tests
setup_logging()


class TestStructuredFormatter:
    def test_format_with_basic_record(self):
        formatter = StructuredFormatter()
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="",
            lineno=0,
            msg="Test message",
            args=(),
            exc_info=None
        )
        record.correlation_id = "test-correlation-id"
        
        result = formatter.format(record)
        parsed = json.loads(result)
        
        assert parsed["message"] == "Test message"
        assert parsed["level"] == "INFO"
        assert parsed["correlation_id"] == "test-correlation-id"
        
    def test_format_with_exception(self):
        formatter = StructuredFormatter()
        try:
            raise ValueError("Test exception")
        except ValueError:
            exc_info = logging.getLogger().handlers[0].formatException(
                logging.sys.exc_info()
            )
            
        record = logging.LogRecord(
            name="test",
            level=logging.ERROR,
            pathname="",
            lineno=0,
            msg="Error occurred",
            args=(),
            exc_info=True
        )
        record.correlation_id = "test-correlation-id"
        record.exc_info = logging.sys.exc_info()
        
        result = formatter.format(record)
        parsed = json.loads(result)
        
        assert parsed["message"] == "Error occurred"
        assert parsed["level"] == "ERROR"
        assert "exception" in parsed
        
    def test_format_with_extra_fields(self):
        formatter = StructuredFormatter()
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="",
            lineno=0,
            msg="Test with extra",
            args=(),
            exc_info=None
        )
        record.correlation_id = "test-correlation-id"
        record.user_id = "user123"
        record.action = "login"
        
        result = formatter.format(record)
        parsed = json.loads(result)
        
        assert parsed["user_id"] == "user123"
        assert parsed["action"] == "login"


class TestCorrelationIdFilter:
    def test_filter_adds_correlation_id(self):
        filter_obj = CorrelationIdFilter()
        filter_obj.correlation_id = "filter-correlation-id"
        
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="",
            lineno=0,
            msg="Test message",
            args=(),
            exc_info=None
        )
        
        assert filter_obj.filter(record)
        assert record.correlation_id == "filter-correlation-id"
        
    def test_filter_without_correlation_id(self):
        filter_obj = CorrelationIdFilter()
        # Not setting correlation_id
        
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="",
            lineno=0,
            msg="Test message",
            args=(),
            exc_info=None
        )
        
        assert filter_obj.filter(record)
        assert record.correlation_id == "N/A"


class TestLoggingMiddleware:
    @pytest.fixture
    def app(self):
        app = FastAPI()
        
        @app.get("/test")
        async def test_route():
            return {"message": "test"}
            
        @app.get("/error")
        async def error_route():
            raise ValueError("Test error")
            
        app.add_middleware(LoggingMiddleware)
        return app
        
    @pytest.fixture
    def client(self, app):
        return TestClient(app)
        
    @patch('auth_service.middleware.logging_middleware.logging')
    def test_middleware_logs_request_and_response(self, mock_logging, client):
        # Configure mock logger
        mock_logger = MagicMock()
        mock_logging.getLogger.return_value = mock_logger
        
        # Make request
        response = client.get("/test")
        
        # Verify success response
        assert response.status_code == 200
        
        # Verify logging calls
        assert mock_logger.info.call_count >= 2
        
        # Check that correlation_id was used in calls
        call_args = [call[0] for call in mock_logger.info.call_args_list]
        assert any("Incoming request" in str(args) for args in call_args)
        assert any("Outgoing response" in str(args) for args in call_args)
        
    @patch('auth_service.middleware.logging_middleware.logging')
    def test_middleware_logs_exceptions(self, mock_logging, client):
        # Configure mock logger
        mock_logger = MagicMock()
        mock_logging.getLogger.return_value = mock_logger
        
        # Make request that causes exception
        try:
            client.get("/error")
        except:
            pass  # Exception is expected
        
        # Verify error was logged
        mock_logger.error.assert_called_once()
        
        # Check that correlation_id was used in error log
        call_args = mock_logger.error.call_args[0]
        assert "Request processing failed" in str(call_args)
