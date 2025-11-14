.DEFAULT_GOAL := help
.PHONY: help install add remove sync clean dev dev-backend dev-frontend format format-check lint typecheck test check build run migrate migration db-upgrade db-downgrade reset-db

# Default target
help:
	@echo "{{ cookiecutter.project_name }} - Main Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  make install         - Install all dependencies (backend + frontend)"
	@echo "  make add             - Add Python dependency (use PKG='package')"
	@echo "  make remove          - Remove Python dependency (use PKG='package')"
	@echo "  make sync            - Sync dependencies with lockfile"
	@echo "  make clean           - Remove build artifacts and caches"
	@echo ""
	@echo "Development:"
	@echo "  make dev             - Start both backend and frontend with live reload"
	@echo "  make dev-backend     - Start only backend server"
	@echo "  make dev-frontend    - Start only frontend dev server"
	@echo ""
	@echo "Quality Checks:"
	@echo "  make format          - Auto-format code (Python + JavaScript)"
	@echo "  make format-check    - Check code formatting without modifying"
	@echo "  make lint            - Run linter (ruff)"
	@echo "  make typecheck       - Run type checker (pyright)"
	@echo "  make test            - Run tests with coverage"
	@echo "  make check           - Run all quality checks"
	@echo ""
	@echo "Database:"
	@echo "  make migrate         - Run pending migrations"
	@echo "  make migration       - Create new migration (use MSG='description')"
	@echo "  make db-upgrade      - Apply migrations (alias for migrate)"
	@echo "  make db-downgrade    - Rollback one migration"
	@echo "  make reset-db        - Drop and recreate database"
	@echo ""
	@echo "Build & Production:"
	@echo "  make build           - Build production frontend"
	@echo "  make run             - Run production server"
	@echo ""
	@echo "Subdirectory Makefiles:"
	@echo "  cd backend && make help   - See backend-specific targets"
	@echo "  cd frontend && make help  - See frontend-specific targets"

# Setup & Dependencies (uv project management)
install:
	@echo "Installing all dependencies..."
	@$(MAKE) -C backend install
	@$(MAKE) -C frontend install
	@echo "✓ All dependencies installed"

add:
	@$(MAKE) -C backend add PKG="$(PKG)"

remove:
	@$(MAKE) -C backend remove PKG="$(PKG)"

sync:
	@$(MAKE) -C backend sync

clean:
	@echo "Cleaning all build artifacts..."
	@$(MAKE) -C backend clean
	@$(MAKE) -C frontend clean
	@echo "✓ Cleaned"

# Development
dev:
	@echo "Starting development servers..."
	cd backend && uv run python ../scripts/dev.py

dev-backend:
	@$(MAKE) -C backend dev

dev-frontend:
	@$(MAKE) -C frontend dev

# Quality Checks
format:
	@echo "Formatting all code..."
	@$(MAKE) -C backend format
	@$(MAKE) -C frontend format
	@echo "✓ All code formatted"

format-check:
	@echo "Checking code formatting..."
	@$(MAKE) -C backend format-check
	@$(MAKE) -C frontend format-check
	@echo "✓ Format check passed"

lint:
	@$(MAKE) -C backend lint

typecheck:
	@$(MAKE) -C backend typecheck

test:
	@$(MAKE) -C backend test

check: format-check lint typecheck test
	@echo "✓ All quality checks passed"

# Database
migrate:
	@$(MAKE) -C backend migrate

migration:
	@$(MAKE) -C backend migration MSG="$(MSG)"

db-upgrade:
	@$(MAKE) -C backend db-upgrade

db-downgrade:
	@$(MAKE) -C backend db-downgrade

reset-db:
	@$(MAKE) -C backend reset-db

# Build & Production
build:
	@$(MAKE) -C frontend build

run:
	@echo "Starting production server..."
	cd backend && uv run uvicorn app.main:app --host 0.0.0.0 --port {{ cookiecutter.backend_port }}
