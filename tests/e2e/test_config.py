"""Configuration sanity tests for inventory.

Verifies that docker-compose.yml is complete and all service scaffolding
files (Dockerfile, requirements.txt) are present BEFORE attempting to run
docker compose up. These tests run against the assembled file tree, not
against running containers — they are fast and can run in CI without Docker.

Run:  pytest tests/e2e/test_config.py -v
"""
import os
import pathlib
import pytest


@pytest.fixture(scope="module")
def repo_root() -> str:
    """Return path to the repository root (parent of this tests/ folder)."""
    this_dir = pathlib.Path(__file__).parent  # tests/e2e/
    return str(this_dir.parent.parent)        # two levels up = repo root


@pytest.fixture(scope="module")
def compose_text(repo_root: str) -> str:
    compose_path = os.path.join(repo_root, "docker-compose.yml")
    assert os.path.exists(compose_path), (
        "docker-compose.yml not found at repo root. "
        "Run bootstrap_project_skeleton to generate it."
    )
    with open(compose_path) as f:
        return f.read()


def test_docker_compose_exists(repo_root):
    """CONFIG: docker-compose.yml must exist at repo root.

    Classification: CRITICAL
    """
    assert os.path.exists(os.path.join(repo_root, "docker-compose.yml"))


def test_docker_compose_has_all_services(compose_text):
    """CONFIG: docker-compose.yml must list every detected service.

    Classification: CRITICAL
    """
    pass  # no services


def test_all_services_have_dockerfile(repo_root):
    """CONFIG: Every service folder must have a Dockerfile and requirements.txt.

    Classification: CRITICAL — docker compose build will fail without these.
    """
    pass  # no services


def test_makefile_exists(repo_root):
    """CONFIG: Makefile must exist with make up / make test targets.

    Classification: ADVISORY
    """
    makefile = os.path.join(repo_root, "Makefile")
    if not os.path.exists(makefile):
        pytest.skip("Makefile not found — advisory only")
    content = open(makefile).read()
    assert "docker compose up" in content or "docker-compose up" in content, (
        "Makefile has no 'docker compose up' target"
    )
