import pytest
from unittest.mock import patch, AsyncMock
from datetime import datetime
from app.services.alerting import check_low_stock_and_generate_alerts, send_alert_notification
from app.schemas.alerting import AlertCreate, AlertChannel

@pytest.mark.asyncio
async def test_check_low_stock_and_generate_alerts():
    # Mock the get_low_stock_items function
    with patch('alerting_service.alerts.get_low_stock_items', new=AsyncMock()) as mock_get_items:
        mock_get_items.return_value = [
            {
                "product_id": "product_123",
                "location_id": "location_456",
                "current_stock": 5,
                "reorder_point": 10
            }
        ]
        
        # Mock the send_alert_notification function
        with patch('alerting_service.alerts.send_alert_notification', new=AsyncMock()) as mock_send:
            await check_low_stock_and_generate_alerts()
            
            # Verify get_low_stock_items was called
            mock_get_items.assert_called_once()
            
            # Verify send_alert_notification was called with correct alert
            mock_send.assert_called_once()
            args, _ = mock_send.call_args
            alert = args[0]
            assert alert.product_id == "product_123"
            assert alert.current_stock == 5
            assert alert.reorder_point == 10

@pytest.mark.asyncio
async def test_send_alert_notification():
    alert = AlertCreate(
        id="test_alert_123",
        product_id="product_123",
        location_id="location_456",
        current_stock=5,
        reorder_point=10,
        timestamp=datetime.now(),
        channels=[AlertChannel.IN_APP, AlertChannel.EMAIL, AlertChannel.SMS]
    )
    
    # Mock all notification sending functions
    with patch('alerting_service.alerts.send_in_app_notification', new=AsyncMock()) as mock_in_app, \
         patch('alerting_service.alerts.send_email_notification', new=AsyncMock()) as mock_email, \
         patch('alerting_service.alerts.send_sms_notification', new=AsyncMock()) as mock_sms:
        
        await send_alert_notification(alert)
        
        # Verify all notification methods were called
        mock_in_app.assert_called_once()
        mock_email.assert_called_once()
        mock_sms.assert_called_once()
