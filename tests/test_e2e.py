"""End-to-end test for cookiecutter template.

This test validates the entire cookiecutter template by:
1. Generating a test project
2. Verifying all expected files exist
3. Installing dependencies
4. Running quality checks
5. Starting servers and testing HTTP responses
"""

import os
import signal
import subprocess
import time
from pathlib import Path

import pytest
import requests
from cookiecutter.main import cookiecutter


def run_in_project(cmd, cwd, **kwargs):
    """Run a command in the project without parent venv interference."""
    env = os.environ.copy()
    # Remove virtual environment variables to avoid conflicts
    env.pop("VIRTUAL_ENV", None)
    env.pop("PYTHONHOME", None)
    return subprocess.run(cmd, cwd=cwd, env=env, **kwargs)


@pytest.fixture
def test_project(tmp_path):
    """Generate a test project using the cookiecutter template."""
    template_dir = Path(__file__).parent.parent

    # Generate project with default values
    project_path = cookiecutter(
        str(template_dir),
        output_dir=str(tmp_path),
        no_input=True,
        extra_context={
            "project_name": "Test App",
            "project_slug": "test-app",
            "project_description": "A test application",
            "author_name": "Test Author",
            "author_email": "test@example.com",
            "python_version": "3.13",
            "backend_port": "8000",
            "frontend_port": "5173",
        },
    )

    return Path(project_path)


def test_project_structure(test_project):
    """Test that all expected files and directories are created."""
    # Root files
    assert (test_project / "README.md").exists()
    assert (test_project / "Makefile").exists()
    assert (test_project / ".gitignore").exists()
    assert (test_project / ".env.example").exists()

    # Backend structure
    backend = test_project / "backend"
    assert backend.exists()
    assert (backend / "pyproject.toml").exists()
    assert (backend / "alembic.ini").exists()
    assert (backend / "app" / "__init__.py").exists()
    assert (backend / "app" / "main.py").exists()
    assert (backend / "app" / "config.py").exists()
    assert (backend / "app" / "database.py").exists()
    assert (backend / "app" / "models" / "user.py").exists()
    assert (backend / "app" / "routers" / "users.py").exists()
    assert (backend / "app" / "schemas" / "user.py").exists()
    assert (backend / "tests" / "conftest.py").exists()
    assert (backend / "tests" / "test_api.py").exists()
    assert (backend / "alembic" / "env.py").exists()

    # Frontend structure
    frontend = test_project / "frontend"
    assert frontend.exists()
    assert (frontend / "package.json").exists()
    assert (frontend / "vite.config.js").exists()
    assert (frontend / "index.html").exists()
    assert (frontend / ".prettierrc").exists()
    assert (frontend / "src" / "main.js").exists()
    assert (frontend / "src" / "api.js").exists()
    assert (frontend / "src" / "styles" / "reset.css").exists()
    assert (frontend / "src" / "styles" / "variables.css").exists()
    assert (frontend / "src" / "styles" / "main.css").exists()

    # Scripts
    assert (test_project / "scripts" / "dev.py").exists()


def test_install_dependencies(test_project):
    """Test that 'make install' successfully installs all dependencies."""
    result = run_in_project(
        ["make", "install"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=300,  # 5 minutes timeout
    )

    assert result.returncode == 0, f"Install failed: {result.stderr}"

    # Verify backend dependencies installed
    assert (test_project / "backend" / ".venv").exists()

    # Verify frontend dependencies installed
    assert (test_project / "frontend" / "node_modules").exists()


def test_quality_checks(test_project):
    """Test that all quality checks pass."""
    # First ensure dependencies are installed
    run_in_project(
        ["make", "install"],
        cwd=test_project,
        capture_output=True,
        timeout=300,
    )

    # Run format check
    result = run_in_project(
        ["make", "format-check"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, f"Format check failed: {result.stderr}"

    # Run lint
    result = run_in_project(
        ["make", "lint"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, f"Lint failed: {result.stderr}"

    # Run type check
    result = run_in_project(
        ["make", "typecheck"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, f"Type check failed: {result.stderr}"

    # Run tests
    result = run_in_project(
        ["make", "test"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, f"Tests failed: {result.stderr}"


def test_servers_start(test_project):
    """Test that development servers start and respond to requests."""
    # Install dependencies first
    run_in_project(
        ["make", "install"],
        cwd=test_project,
        capture_output=True,
        timeout=300,
    )

    # Kill any existing processes on ports 8000 and 5173
    subprocess.run(["lsof", "-ti:8000"], capture_output=True).stdout.strip()
    if processes := subprocess.run(["lsof", "-ti:8000"], capture_output=True).stdout.strip():
        subprocess.run(["kill", "-9"] + processes.decode().split(), check=False)
    if processes := subprocess.run(["lsof", "-ti:5173"], capture_output=True).stdout.strip():
        subprocess.run(["kill", "-9"] + processes.decode().split(), check=False)
    time.sleep(2)  # Wait for ports to be released

    # Prepare environment without parent venv
    env = os.environ.copy()
    env.pop("VIRTUAL_ENV", None)
    env.pop("PYTHONHOME", None)

    # Start backend server
    backend_process = subprocess.Popen(
        ["make", "dev-backend"],
        cwd=test_project,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
    )

    # Start frontend server
    frontend_process = subprocess.Popen(
        ["make", "dev-frontend"],
        cwd=test_project,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
    )

    try:
        # Wait for servers to start
        time.sleep(15)

        # Test backend health endpoint
        max_retries = 10
        backend_ok = False
        for i in range(max_retries):
            try:
                response = requests.get("http://localhost:8000/api/health", timeout=5)
                assert response.status_code == 200
                assert response.json() == {"status": "ok"}
                backend_ok = True
                break
            except (requests.ConnectionError, requests.Timeout):
                if i == max_retries - 1:
                    # Capture server logs for debugging
                    backend_stdout, backend_stderr = backend_process.communicate(timeout=1)
                    print(f"Backend stdout: {backend_stdout}")
                    print(f"Backend stderr: {backend_stderr}")
                    raise
                time.sleep(3)

        assert backend_ok, "Backend server did not respond"

        # Test frontend server
        for i in range(max_retries):
            try:
                response = requests.get("http://localhost:5173", timeout=5)
                assert response.status_code == 200
                break
            except (requests.ConnectionError, requests.Timeout):
                if i == max_retries - 1:
                    raise
                time.sleep(3)

    finally:
        # Clean shutdown
        backend_process.send_signal(signal.SIGTERM)
        frontend_process.send_signal(signal.SIGTERM)

        try:
            backend_process.wait(timeout=5)
            frontend_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            backend_process.kill()
            frontend_process.kill()


def test_database_migrations(test_project):
    """Test that database migrations work correctly."""
    # Install dependencies
    run_in_project(
        ["make", "install"],
        cwd=test_project,
        capture_output=True,
        timeout=300,
    )

    # Check that initial migration was created
    migrations_dir = test_project / "backend" / "alembic" / "versions"
    assert migrations_dir.exists()
    migrations = list(migrations_dir.glob("*.py"))
    assert len(migrations) > 0, "No migrations were created"

    # Verify database was created
    db_file = test_project / "backend" / "data" / "app.db"
    assert db_file.exists(), "Database file was not created"

    # Test creating a new migration
    result = run_in_project(
        ["make", "migration", "MSG=test_migration"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, f"Migration creation failed: {result.stderr}"

    # Check that new migration was created
    new_migrations = list(migrations_dir.glob("*.py"))
    assert len(new_migrations) > len(migrations), "New migration was not created"


def test_build_production(test_project):
    """Test that production build works correctly."""
    # Install dependencies
    run_in_project(
        ["make", "install"],
        cwd=test_project,
        capture_output=True,
        timeout=300,
    )

    # Build for production
    result = run_in_project(
        ["make", "build"],
        cwd=test_project,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, f"Build failed: {result.stderr}"

    # Verify static files were created
    static_dir = test_project / "backend" / "static"
    assert static_dir.exists(), "Static directory was not created"
    assert (static_dir / "index.html").exists(), "index.html was not built"
    assert len(list(static_dir.glob("assets/*.js"))) > 0, "JS assets were not built"
