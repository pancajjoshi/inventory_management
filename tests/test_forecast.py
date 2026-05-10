import pytest
from unittest.mock import Mock, patch
from sqlalchemy.orm import Session
from app.services.forecasting import generate_forecast, train_model, prepare_data_for_forecast
from app.models.forecasting import SalesData
import pandas as pd
from datetime import datetime

@pytest.fixture
def sample_sales_data():
    return [
        SalesData(id=1, product_id=1, location_id=1, quantity_sold=10, sale_date=datetime(2023, 1, 1), revenue=100.0),
        SalesData(id=2, product_id=1, location_id=1, quantity_sold=15, sale_date=datetime(2023, 1, 2), revenue=150.0),
        SalesData(id=3, product_id=1, location_id=1, quantity_sold=12, sale_date=datetime(2023, 1, 3), revenue=120.0),
    ]

@pytest.fixture
def sample_dataframe():
    data = {
        'quantity': [10, 15, 12, 20, 18, 25, 22]
    }
    dates = pd.date_range('2023-01-01', periods=7, freq='D')
    return pd.DataFrame(data, index=dates)

@patch('forecasting_service.forecast.fetch_sales_data')
def test_generate_forecast_success(mock_fetch_data, sample_sales_data):
    # Arrange
    mock_db = Mock(spec=Session)
    mock_fetch_data.return_value = sample_sales_data
    
    # Act
    result = generate_forecast(mock_db, 1, "daily")
    
    # Assert
    assert result["product_id"] == 1
    assert result["granularity"] == "daily"
    assert len(result["forecast_items"]) > 0
    assert "predicted_quantity" in result["forecast_items"][0]
    assert "mape" in result["forecast_items"][0]

def test_prepare_data_for_forecast_daily(sample_dataframe):
    # Act
    result = prepare_data_for_forecast([
        SalesData(product_id=1, location_id=1, quantity_sold=10, sale_date=pd.Timestamp('2023-01-01')),
        SalesData(product_id=1, location_id=1, quantity_sold=15, sale_date=pd.Timestamp('2023-01-02')),
    ], "daily")
    
    # Assert
    assert len(result) == 2
    assert result.index.freq == 'D'

def test_prepare_data_for_forecast_weekly(sample_dataframe):
    # Act
    result = prepare_data_for_forecast([
        SalesData(product_id=1, location_id=1, quantity_sold=10, sale_date=pd.Timestamp('2023-01-01')),
        SalesData(product_id=1, location_id=1, quantity_sold=15, sale_date=pd.Timestamp('2023-01-08')),
    ], "weekly")
    
    # Assert
    assert len(result) == 2
    assert result.index.freq == 'W-SUN'

def test_train_model(sample_dataframe):
    # Arrange
    sample_dataframe['days_since_start'] = (sample_dataframe.index - sample_dataframe.index.min()).days
    sample_dataframe['day_of_week'] = sample_dataframe.index.dayofweek
    sample_dataframe['month'] = sample_dataframe.index.month
    
    # Act
    model = train_model(sample_dataframe)
    
    # Assert
    assert model is not None
    assert hasattr(model, 'predict')

@patch('forecasting_service.forecast.fetch_sales_data')
def test_generate_forecast_insufficient_data(mock_fetch_data):
    # Arrange
    mock_db = Mock(spec=Session)
    mock_fetch_data.return_value = []
    
    # Act & Assert
    with pytest.raises(ValueError, match="Insufficient sales data for forecasting"):
        generate_forecast(mock_db, 1, "daily")