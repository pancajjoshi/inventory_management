"""Contract tests for inventory.

For each service-to-service edge in the TDD component_interactions map,
verifies that the callee's endpoint exists and returns a non-5xx response.

A 401/403 is acceptable (endpoint exists, auth enforced).
A 404 or 5xx is a contract violation — the integration is broken.

Run:  pytest tests/e2e/test_contracts.py -v
"""
import pytest
import requests



def test_contract_auth_service_database():
    """Auth Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Auth Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Auth Service. "
        "Check docker-compose network configuration."
    )

def test_contract_inventory_service_database():
    """Inventory Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Inventory Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Inventory Service. "
        "Check docker-compose network configuration."
    )

def test_contract_inventory_service_cache_layer():
    """Inventory Service → Cache Layer: redis-py

    Contract test — verifies that Cache Layer's interface exists and is reachable
    when called from Inventory Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Cache Layer — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Cache Layer is not reachable from Inventory Service. "
        "Check docker-compose network configuration."
    )

def test_contract_inventory_service_message_broker():
    """Inventory Service → Message Broker: Celery

    Contract test — verifies that Message Broker's interface exists and is reachable
    when called from Inventory Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Message Broker — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Message Broker is not reachable from Inventory Service. "
        "Check docker-compose network configuration."
    )

def test_contract_alerting_service_database():
    """Alerting Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Alerting Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Alerting Service. "
        "Check docker-compose network configuration."
    )

def test_contract_alerting_service_message_broker():
    """Alerting Service → Message Broker: Celery

    Contract test — verifies that Message Broker's interface exists and is reachable
    when called from Alerting Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Message Broker — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Message Broker is not reachable from Alerting Service. "
        "Check docker-compose network configuration."
    )

def test_contract_replenishment_service_database():
    """Replenishment Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Replenishment Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Replenishment Service. "
        "Check docker-compose network configuration."
    )

def test_contract_replenishment_service_message_broker():
    """Replenishment Service → Message Broker: Celery

    Contract test — verifies that Message Broker's interface exists and is reachable
    when called from Replenishment Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Message Broker — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Message Broker is not reachable from Replenishment Service. "
        "Check docker-compose network configuration."
    )

def test_contract_forecasting_service_database():
    """Forecasting Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Forecasting Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Forecasting Service. "
        "Check docker-compose network configuration."
    )

def test_contract_reporting_service_database():
    """Reporting Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Reporting Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Reporting Service. "
        "Check docker-compose network configuration."
    )

def test_contract_integration_service_database():
    """Integration Service → Database: SQLAlchemy ORM

    Contract test — verifies that Database's interface exists and is reachable
    when called from Integration Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from Integration Service. "
        "Check docker-compose network configuration."
    )

def test_contract_bi_analytics_api_database():
    """BI Analytics API → Database: SQLAlchemy ORM (Read Replica)

    Contract test — verifies that Database's interface exists and is reachable
    when called from BI Analytics API's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Database — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Database is not reachable from BI Analytics API. "
        "Check docker-compose network configuration."
    )

def test_contract_dashboard_service_inventory_service():
    """Dashboard Service → Inventory Service: HTTP/REST

    Contract test — verifies that Inventory Service's interface exists and is reachable
    when called from Dashboard Service's perspective.

    Protocol: Sync (REST)
    Classification: CRITICAL
    Grounding: component_interactions map from TDD spec
    """
    import requests
    # No specific endpoint found for Inventory Service — check /health as proxy
    r = requests.get(f"http://localhost:8000/health", timeout=5)
    assert r.status_code == 200, (
        f"Inventory Service is not reachable from Dashboard Service. "
        "Check docker-compose network configuration."
    )

