.DEFAULT_GOAL := help
.PHONY: help install add remove sync clean dev format format-check lint typecheck test migrate migration db-upgrade db-downgrade reset-db

help:
	@echo "Backend Makefile (uv project management)"
	@echo ""
	@echo "Available targets:"
	@echo "  make install       - Install Python dependencies (uv sync)"
	@echo "  make add           - Add dependency (use PKG='package')"
	@echo "  make remove        - Remove dependency (use PKG='package')"
	@echo "  make sync          - Sync dependencies with lockfile"
	@echo "  make dev           - Start development server with hot reload"
	@echo "  make format        - Auto-format code"
	@echo "  make format-check  - Check code formatting"
	@echo "  make lint          - Run linter"
	@echo "  make typecheck     - Run type checker"
	@echo "  make test          - Run tests with coverage"
	@echo "  make migrate       - Run pending migrations"
	@echo "  make migration     - Create new migration (use MSG='description')"
	@echo "  make db-downgrade  - Rollback one migration"
	@echo "  make reset-db      - Drop and recreate database"
	@echo "  make clean         - Remove build artifacts"

# Dependencies (uv project management)
install:
	@echo "Installing Python dependencies with uv..."
	uv sync --all-extras
	@echo "✓ Python dependencies installed"

add:
	@if [ -z "$(PKG)" ]; then \
		echo "Error: Please provide a package name with PKG='package'"; \
		exit 1; \
	fi
	@echo "Adding dependency: $(PKG)"
	uv add $(PKG)
	@echo "✓ Dependency added"

remove:
	@if [ -z "$(PKG)" ]; then \
		echo "Error: Please provide a package name with PKG='package'"; \
		exit 1; \
	fi
	@echo "Removing dependency: $(PKG)"
	uv remove $(PKG)
	@echo "✓ Dependency removed"

sync:
	@echo "Syncing dependencies with uv..."
	uv sync --all-extras
	@echo "✓ Dependencies synced"

# Development
dev:
	@echo "Starting backend server with hot reload..."
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port {{ cookiecutter.backend_port }}

# Code quality
format:
	@echo "Formatting Python code..."
	uv run ruff format .
	@echo "✓ Code formatted"

format-check:
	@echo "Checking Python formatting..."
	uv run ruff format --check .

lint:
	@echo "Running Python linter..."
	uv run ruff check .

typecheck:
	@echo "Running type checker..."
	uv run pyright

test:
	@echo "Running tests..."
	uv run pytest

# Database
migrate: db-upgrade

migration:
	@if [ -z "$(MSG)" ]; then \
		echo "Error: Please provide a migration message with MSG='your message'"; \
		exit 1; \
	fi
	@echo "Creating migration: $(MSG)"
	uv run alembic revision --autogenerate -m "$(MSG)"
	@echo "✓ Migration created"

db-upgrade:
	@echo "Running migrations..."
	uv run alembic upgrade head
	@echo "✓ Migrations applied"

db-downgrade:
	@echo "Rolling back migration..."
	uv run alembic downgrade -1
	@echo "✓ Migration rolled back"

reset-db:
	@echo "Resetting database..."
	rm -f data/app.db
	mkdir -p data
	uv run alembic upgrade head
	@echo "✓ Database reset"

# Cleanup
clean:
	@echo "Cleaning backend artifacts..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name ".coverage" -delete 2>/dev/null || true
	rm -rf static 2>/dev/null || true
	@echo "✓ Backend cleaned"
