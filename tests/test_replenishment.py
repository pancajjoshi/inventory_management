import pytest
from unittest.mock import patch, MagicMock
from sqlalchemy.orm import Session
from replenishment_service.replenishment import (
    calculate_safety_stock,
    determine_urgency,
    calculate_recommended_quantity,
    generate_replenishment_suggestions
)
from app.models import replenishment as models, schemas
from datetime import datetime, timedelta

class TestReplenishmentAlgorithms:
    def test_calculate_safety_stock(self):
        # Test with known values
        result = calculate_safety_stock(lead_time_days=5, daily_demand=10.0, service_level=1.65)
        expected = int(1.65 * 10.0 * (5 ** 0.5))
        assert result == expected
        
        # Test with zero demand
        result = calculate_safety_stock(lead_time_days=5, daily_demand=0.0)
        assert result == 0
    
    def test_determine_urgency(self):
        # Test critical urgency
        result = determine_urgency(current_stock=50, reorder_point=100, recommended_qty=60)
        assert result == schemas.UrgencyLevel.CRITICAL
        
        # Test high urgency
        result = determine_urgency(current_stock=120, reorder_point=100, recommended_qty=60)
        assert result == schemas.UrgencyLevel.HIGH
        
        # Test medium urgency
        result = determine_urgency(current_stock=180, reorder_point=100, recommended_qty=60)
        assert result == schemas.UrgencyLevel.MEDIUM
        
        # Test low urgency
        result = determine_urgency(current_stock=250, reorder_point=100, recommended_qty=60)
        assert result == schemas.UrgencyLevel.LOW
    
    def test_calculate_recommended_quantity(self):
        # Test normal calculation
        result = calculate_recommended_quantity(
            current_stock=50,
            forecasted_demand=300,  # 10 per day for 30 days
            lead_time_days=5,
            reorder_point=100
        )
        
        # Daily demand = 10
        # Safety stock = 1.65 * 10 * sqrt(5) ≈ 37
        # Required stock = 10 * 5 + 37 = 87
        # Recommended qty = 87 - 50 = 37, rounded up to 40
        assert result >= 40
        
        # Test when current stock is below reorder point
        result = calculate_recommended_quantity(
            current_stock=30,
            forecasted_demand=300,
            lead_time_days=5,
            reorder_point=100
        )
        # Should order at least enough to reach reorder point: 100 - 30 = 70
        assert result >= 70
    
    @patch('replenishment_service.replenishment.uuid')
    def test_generate_replenishment_suggestions(self, mock_uuid):
        # Setup mock
        mock_uuid.uuid4.return_value = 'test-uuid'
        
        # Create mock database session
        mock_db = MagicMock(spec=Session)
        
        # Create mock products
        mock_product = MagicMock()
        mock_product.id = 'product-1'
        mock_product.current_stock = 50
        mock_product.reorder_point = 100
        mock_product.lead_time_days = 5
        
        # Create mock forecast
        mock_forecast = MagicMock()
        mock_forecast.product_id = 'product-1'
        mock_forecast.predicted_demand = 300
        mock_forecast.forecast_date = datetime.utcnow() + timedelta(days=15)
        
        # Setup query chain mocks
        mock_query = MagicMock()
        mock_db.query.return_value = mock_query
        mock_query.all.return_value = [mock_product]
        mock_query.filter.return_value = mock_query
        mock_query.order_by.return_value = mock_query
        mock_query.first.return_value = mock_forecast
        
        # Execute function
        generate_replenishment_suggestions(mock_db)
        
        # Verify interactions
        assert mock_db.query.call_count == 2
        mock_db.add.assert_called_once()
        mock_db.commit.assert_called_once()
    
    def test_generate_replenishment_suggestions_no_forecast(self):
        # Create mock database session
        mock_db = MagicMock(spec=Session)
        
        # Create mock product
        mock_product = MagicMock()
        mock_product.id = 'product-1'
        
        # Setup query chain mocks
        mock_query = MagicMock()
        mock_db.query.return_value = mock_query
        mock_query.all.return_value = [mock_product]
        mock_query.filter.return_value = mock_query
        mock_query.order_by.return_value = mock_query
        mock_query.first.return_value = None  # No forecast found
        
        # Execute function
        generate_replenishment_suggestions(mock_db)
        
        # Verify that no suggestion was added
        mock_db.add.assert_not_called()
        mock_db.commit.assert_called_once()
