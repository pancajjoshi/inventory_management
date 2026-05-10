.PHONY: help up down build logs test e2e e2e-critical clean

help:
	@echo 'Available targets:'
	@echo '  make up           - Start all services (docker compose up -d)'
	@echo '  make down         - Stop all services'
	@echo '  make build        - Rebuild all service images'
	@echo '  make logs         - Tail logs from all services'
	@echo '  make test         - Run per-service unit + integration tests'
	@echo '  make e2e          - Run ALL e2e tests (smoke, cross-service, contracts, config)'
	@echo '  make e2e-critical - Run ONLY @critical e2e tests (release gate)'
	@echo '  make clean        - Remove containers + volumes'

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f

SERVICES = 
test:
	@for svc in $(SERVICES); do \
	  echo "── $$svc ──"; \
	  (cd $$svc && python -m pytest tests/ -q) || true; \
	done

e2e: up
	@echo '── Running E2E tests (smoke + cross-service + contracts + config) ──'
	python -m pytest tests/e2e/ -v --tb=short

e2e-critical: up
	@echo '── Running CRITICAL E2E tests (release gate) ──'
	python -m pytest tests/e2e/ -v -m critical --tb=short

clean:
	docker compose down -v
