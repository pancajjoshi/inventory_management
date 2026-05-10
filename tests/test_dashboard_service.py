import pytest
import asyncio
import json
from fastapi import FastAPI
from fastapi.testclient import TestClient
from dashboard_service.main import app, connected_clients

test_client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_clients():
    """Clear connected clients before each test"""
    connected_clients.clear()
    yield
    connected_clients.clear()

def test_health_check():
    """Test health check endpoint"""
    response = test_client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "connected_clients" in data

def test_websocket_connection():
    """Test WebSocket connection"""
    with test_client.websocket_connect("/ws/stock-updates") as websocket:
        # Send a message
        websocket.send_text("warehouse-1")
        
        # Receive response
        data = websocket.receive_text()
        stock_data = json.loads(data)
        
        # Verify response structure
        assert "location" in stock_data
        assert "items" in stock_data
        assert isinstance(stock_data["items"], list)

def test_multiple_websocket_connections():
    """Test multiple WebSocket connections"""
    clients = []
    
    try:
        # Create multiple connections
        for i in range(3):
            client = test_client.websocket_connect("/ws/stock-updates")
            clients.append(client)
            websocket = client.__enter__()
            websocket.send_text("warehouse-1")
            
        # Check that all clients are connected
        response = test_client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["connected_clients"] == 3
        
    finally:
        # Clean up connections
        for client in clients:
            client.__exit__(None, None, None)
        
        # Verify clients are cleaned up
        response = test_client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["connected_clients"] == 0
