import pytest
import asyncio
from unittest.mock import AsyncMock, patch
from app.cache import RedisCache

@pytest.fixture
async def redis_cache():
    cache = RedisCache()
    # Mock the redis client
    cache.redis_client = AsyncMock()
    yield cache
    await cache.close()
    
@pytest.mark.asyncio
async def test_get_stock_level_cache_hit(redis_cache):
    # Arrange
    product_id = "test_product_123"
    expected_data = {"product_id": "test_product_123", "quantity": 10}
    redis_cache.redis_client.get.return_value = '{"product_id": "test_product_123", "quantity": 10}'
    
    # Act
    result = await redis_cache.get_stock_level(product_id)
    
    # Assert
    assert result == expected_data
    redis_cache.redis_client.get.assert_called_once_with("stock:test_product_123")

@pytest.mark.asyncio
async def test_get_stock_level_cache_miss(redis_cache):
    # Arrange
    product_id = "test_product_123"
    redis_cache.redis_client.get.return_value = None
    
    # Act
    result = await redis_cache.get_stock_level(product_id)
    
    # Assert
    assert result is None
    redis_cache.redis_client.get.assert_called_once_with("stock:test_product_123")

@pytest.mark.asyncio
async def test_set_stock_level(redis_cache):
    # Arrange
    product_id = "test_product_123"
    stock_data = {"product_id": "test_product_123", "quantity": 10}
    
    # Act
    await redis_cache.set_stock_level(product_id, stock_data, 300)
    
    # Assert
    redis_cache.redis_client.set.assert_called_once_with(
        "stock:test_product_123",
        '{"product_id": "test_product_123", "quantity": 10}',
        ex=300
    )

@pytest.mark.asyncio
async def test_invalidate_stock_level(redis_cache):
    # Arrange
    product_id = "test_product_123"
    
    # Act
    await redis_cache.invalidate_stock_level(product_id)
    
    # Assert
    redis_cache.redis_client.delete.assert_called_once_with("stock:test_product_123")

@pytest.mark.asyncio
async def test_cache_connection_error():
    # Arrange
    cache = RedisCache()
    
    # Act & Assert
    with patch('inventory_service.cache.redis.Redis') as mock_redis:
        mock_redis.side_effect = Exception("Connection failed")
        with pytest.raises(Exception, match="Connection failed"):
            await cache.connect()
