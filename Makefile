.PHONY: help install test-template clean

help:
	@echo "Cookiecutter Python Web App Template"
	@echo ""
	@echo "Available targets:"
	@echo "  make install        - Install development dependencies"
	@echo "  make test-template  - Run end-to-end template tests"
	@echo "  make clean          - Remove test artifacts and caches"

install:
	@echo "Installing development dependencies..."
	uv sync --group dev
	@echo "✓ Dependencies installed"

test:
	@echo "Running end-to-end template tests..."
	uv run pytest tests/ -v
	@echo "✓ All tests passed"

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@echo "✓ Cleaned"
