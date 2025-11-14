# {{ cookiecutter.project_name }}

{{ cookiecutter.project_description }}

## Features

- **FastAPI Backend**: Modern Python web framework with async support
- **Vite Frontend**: Fast build tool with plain JavaScript
- **SQLite Database**: Lightweight database with async SQLAlchemy
- **Live Reload**: Hot module replacement for both frontend and backend
- **Type Safety**: Pyright type checking for Python code
- **Code Quality**: Ruff for linting and formatting
- **Testing**: Pytest with async support and coverage reporting
- **Database Migrations**: Alembic for managing schema changes

## Prerequisites

- **Python**: {{ cookiecutter.python_version }} or higher
- **Node.js**: 18.0.0 or higher
- **uv**: Python package manager ([installation](https://docs.astral.sh/uv/))

## Quick Start

```bash
# Install all dependencies
make install

# Start development servers (backend + frontend)
make dev

# The application will be available at:
# - Frontend: http://localhost:{{ cookiecutter.frontend_port }}
# - Backend API: http://localhost:{{ cookiecutter.backend_port }}/api
```

## Project Structure

```
{{ cookiecutter.project_slug }}/
├── backend/                    # Python FastAPI application
│   ├── app/
│   │   ├── main.py            # FastAPI app entry point
│   │   ├── config.py          # Configuration settings
│   │   ├── database.py        # Database setup
│   │   ├── models/            # SQLAlchemy models
│   │   ├── routers/           # API route handlers
│   │   └── schemas/           # Pydantic schemas
│   ├── tests/                 # Backend tests
│   ├── alembic/               # Database migrations
│   └── pyproject.toml         # Python dependencies
├── frontend/                   # Vite JavaScript application
│   ├── src/
│   │   ├── main.js            # App entry point
│   │   ├── api.js             # API client
│   │   └── styles/            # CSS files
│   ├── index.html             # HTML template
│   └── package.json           # Node.js dependencies
├── scripts/
│   └── dev.py                 # Development server manager
└── Makefile                   # Development commands
```

## Available Commands

### Development

```bash
make dev              # Start both backend and frontend with live reload
make dev-backend      # Start only backend server
make dev-frontend     # Start only frontend dev server
```

### Dependencies (uv project management)

```bash
make install          # Install all dependencies (uv sync + npm install)
make add PKG='requests'     # Add a Python dependency
make remove PKG='requests'  # Remove a Python dependency
make sync             # Sync dependencies with lockfile
make clean            # Remove build artifacts and caches
```

### Code Quality

```bash
make format           # Auto-format code (Python + JavaScript)
make format-check     # Check formatting without modifying
make lint             # Run Python linter (ruff)
make typecheck        # Run type checker (pyright)
make test             # Run tests with coverage
make check            # Run all quality checks
```

### Database

```bash
make migrate                    # Apply pending migrations
make migration MSG="description" # Create new migration
make db-upgrade                 # Apply migrations (alias)
make db-downgrade               # Rollback one migration
make reset-db                   # Drop and recreate database
```

### Build & Production

```bash
make build            # Build production frontend
make run              # Run production server
```

## Makefile Structure

This project uses a modular Makefile structure:

- **Root Makefile**: Orchestrates tasks across frontend and backend
- **`backend/Makefile`**: Backend-specific Python tasks
- **`frontend/Makefile`**: Frontend-specific JavaScript tasks

You can run targets from the root or navigate to specific directories:

```bash
# From project root - delegates to sub-Makefiles
make test

# Or work directly in backend/frontend
cd backend && make test
cd frontend && make dev
```

See available targets:
```bash
make help              # Root-level targets
cd backend && make help   # Backend targets
cd frontend && make help  # Frontend targets
```

## Hot Reloading

Both backend and frontend support hot reloading during development:

- **Backend**: Uses uvicorn's `--reload` flag to automatically restart on Python file changes
- **Frontend**: Uses Vite's Hot Module Replacement (HMR) for instant updates without full page reload

Simply run `make dev` and edit files - changes will be reflected automatically!

## Development Workflow

### Adding a New API Endpoint

1. Create a Pydantic schema in `backend/app/schemas/`
2. Add a database model in `backend/app/models/` (if needed)
3. Create a migration: `make migration MSG="add new table"`
4. Apply migration: `make migrate`
5. Implement the route in `backend/app/routers/`
6. Write tests in `backend/tests/`
7. Run tests: `make test`

### Adding a New Frontend Feature

1. Add JavaScript code in `frontend/src/`
2. Update API client in `frontend/src/api.js` (if needed)
3. Add styles in `frontend/src/styles/`
4. Format code: `make format`

### Creating a Database Migration

```bash
# Make changes to your models in backend/app/models/

# Create migration
make migration MSG="add user profile fields"

# Review the migration file in backend/alembic/versions/

# Apply migration
make migrate
```

## Configuration

Environment variables can be set in a `.env` file in the project root. See `.env.example` for available options.

```env
# Application
APP_NAME={{ cookiecutter.project_name }}
DEBUG=false

# Server
HOST=0.0.0.0
PORT={{ cookiecutter.backend_port }}

# Database
DATABASE_URL=sqlite+aiosqlite:///./data/app.db

# CORS
CORS_ORIGINS=["http://localhost:{{ cookiecutter.frontend_port }}"]
```

## Testing

### Backend Tests

```bash
# Run all tests with coverage
make test

# Run specific test file
cd backend && uv run pytest tests/test_api.py

# Run with verbose output
cd backend && uv run pytest -v

# Run specific test
cd backend && uv run pytest tests/test_api.py::test_create_user
```

### Test Coverage

Coverage reports are generated in `backend/htmlcov/`. Open `backend/htmlcov/index.html` in a browser to view detailed coverage.

## Production Deployment

### Build for Production

```bash
# Build frontend
make build

# This creates optimized static files in backend/static/
```

### Run Production Server

```bash
# Run with uvicorn
make run

# Or with custom settings
cd backend && uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

When the backend is running, interactive API documentation is available at:

- **Swagger UI**: http://localhost:{{ cookiecutter.backend_port }}/docs
- **ReDoc**: http://localhost:{{ cookiecutter.backend_port }}/redoc

## Technology Stack

### Backend
- **FastAPI**: Modern web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM with async support
- **Alembic**: Database migration tool
- **Pydantic**: Data validation using Python type hints
- **Uvicorn**: ASGI server
- **Ruff**: Fast Python linter and formatter
- **Pyright**: Static type checker
- **Pytest**: Testing framework

### Frontend
- **Vite**: Fast build tool and dev server
- **Vanilla JavaScript**: No framework overhead
- **Modern CSS**: CSS custom properties, flexbox, grid
- **Prettier**: Code formatter

## Contributing

1. Create a feature branch: `git checkout -b feature/my-feature`
2. Make changes and write tests
3. Run quality checks: `make check`
4. Commit changes: `git commit -m "Add my feature"`
5. Push to branch: `git push origin feature/my-feature`

## License

This project is licensed under the MIT License.

## Author

{{ cookiecutter.author_name }} <{{ cookiecutter.author_email }}>
