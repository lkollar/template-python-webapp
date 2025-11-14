.DEFAULT_GOAL := help
.PHONY: help install clean dev build preview format format-check

help:
	@echo "Frontend Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  make install       - Install Node.js dependencies"
	@echo "  make dev           - Start development server with HMR"
	@echo "  make build         - Build for production"
	@echo "  make preview       - Preview production build"
	@echo "  make format        - Auto-format code"
	@echo "  make format-check  - Check code formatting"
	@echo "  make clean         - Remove build artifacts"

# Dependencies
install:
	@echo "Installing Node.js dependencies..."
	npm install
	@echo "✓ Node.js dependencies installed"

# Development
dev:
	@echo "Starting frontend dev server with HMR..."
	npm run dev

# Build
build:
	@echo "Building frontend for production..."
	npm run build
	@echo "✓ Frontend built to ../backend/static/"

preview:
	@echo "Previewing production build..."
	npm run preview

# Code quality
format:
	@echo "Formatting JavaScript code..."
	npm run format
	@echo "✓ Code formatted"

format-check:
	@echo "Checking JavaScript formatting..."
	npm run format:check

# Cleanup
clean:
	@echo "Cleaning frontend artifacts..."
	rm -rf node_modules 2>/dev/null || true
	rm -rf dist 2>/dev/null || true
	rm -rf ../backend/static 2>/dev/null || true
	@echo "✓ Frontend cleaned"
