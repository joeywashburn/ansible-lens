.PHONY: help build up down logs restart clean test db-shell app-shell

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

build: ## Build Docker images
	docker-compose build

up: ## Start all services
	docker-compose up -d
	@echo "Service started at http://localhost:8000"

down: ## Stop all services
	docker-compose down

logs: ## View logs (Ctrl+C to exit)
	docker-compose logs -f

restart: ## Restart all services
	docker-compose restart

clean: ## Stop services and remove volumes (WARNING: deletes all data)
	docker-compose down -v

test: ## Send test webhooks
	python3 test_webhook.py

db-shell: ## Open PostgreSQL shell
	docker-compose exec db psql -U ansible_lens -d ansible_lens

app-shell: ## Open shell in app container
	docker-compose exec app /bin/bash

status: ## Show service status
	docker-compose ps

dev: ## Run in development mode (local Python)
	uvicorn app.main:app --reload --port 8000
