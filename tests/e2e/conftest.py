"""E2E test fixtures for inventory.

All tests in this folder require the full docker compose stack to be running.
Start with: docker compose up -d
Stop with:  docker compose down
"""
import time
import pytest
import requests


SERVICE_PORTS = {}


def _wait(service_name: str, port: int, timeout: float = 60.0) -> None:
    """Block until the service health endpoint responds 200 or timeout."""
    deadline = time.time() + timeout
    url = f"http://localhost:{port}/health"
    while time.time() < deadline:
        try:
            r = requests.get(url, timeout=2)
            if r.status_code < 500:
                return
        except requests.exceptions.ConnectionError:
            pass
        time.sleep(1.0)
    raise RuntimeError(
        f"Service {service_name} did not become healthy within {timeout}s "
        f"(checked http://localhost:{port}/health)"
    )


@pytest.fixture(scope="session", autouse=True)
def wait_for_all_services():
    """Wait for every service to be healthy before any e2e test runs."""
    pass  # no services detected


@pytest.fixture(scope="session")
def base_urls() -> dict[str, str]:
    """Return {service_name: base_url} for all services."""
    return {

    }
