#!/usr/bin/env python3
"""Post-generation hook for cookiecutter template.

This script runs after the project structure is generated.
It initializes the project, installs dependencies, and sets up the database.
"""

import os
import subprocess
import sys
from pathlib import Path


def run_command(cmd: list[str], cwd: Path | None = None, check: bool = True) -> bool:
    """Run a shell command and return success status."""
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            check=check,
            capture_output=True,
            text=True,
        )
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {' '.join(cmd)}", file=sys.stderr)
        if e.stderr:
            print(e.stderr, file=sys.stderr)
        return False


def print_step(message: str) -> None:
    """Print a step message."""
    print(f"\n{'='*60}")
    print(f"  {message}")
    print(f"{'='*60}\n")


def main() -> None:
    """Run post-generation setup."""
    project_root = Path.cwd()

    print_step("🎉 Project generated successfully!")

    # Make dev.py executable
    dev_script = project_root / "scripts" / "dev.py"
    if dev_script.exists():
        os.chmod(dev_script, 0o755)

    # Initialize git repository
    print_step("📦 Initializing git repository")
    if run_command(["git", "init"], cwd=project_root):
        run_command(["git", "add", "."], cwd=project_root, check=False)
        run_command(
            ["git", "commit", "-m", "Initial commit from cookiecutter template"],
            cwd=project_root,
            check=False,
        )

    # Install backend dependencies
    print_step("🐍 Installing Python dependencies with uv")
    backend_dir = project_root / "backend"
    if not run_command(["uv", "sync", "--all-extras"], cwd=backend_dir):
        print("⚠️  Failed to install Python dependencies. Please run 'make install' manually.")
        sys.exit(1)

    # Install frontend dependencies
    print_step("📦 Installing Node.js dependencies")
    frontend_dir = project_root / "frontend"
    if not run_command(["npm", "install"], cwd=frontend_dir):
        print("⚠️  Failed to install Node.js dependencies. Please run 'make install' manually.")
        sys.exit(1)

    # Format frontend code
    run_command(["npm", "run", "format"], cwd=frontend_dir, check=False)

    # Create initial migration
    print_step("🗄️  Creating initial database migration")
    if run_command(
        ["uv", "run", "alembic", "revision", "--autogenerate", "-m", "Initial migration"],
        cwd=backend_dir,
    ):
        # Format and fix linting issues in generated code
        run_command(["uv", "run", "ruff", "check", "--fix", "."], cwd=backend_dir, check=False)
        run_command(["uv", "run", "ruff", "format", "."], cwd=backend_dir, check=False)
        # Apply migration
        run_command(["uv", "run", "alembic", "upgrade", "head"], cwd=backend_dir)

    # Success message
    print_step("✅ Setup complete!")
    print("Your project is ready to go!\n")
    print("Quick start:")
    print("  cd {{ cookiecutter.project_slug }}")
    print("  make dev          # Start development servers")
    print("  make help         # See all available commands")
    print()
    print("The application will be available at:")
    print("  Backend:  http://localhost:{{ cookiecutter.backend_port }}/api/health")
    print("  Frontend: http://localhost:{{ cookiecutter.frontend_port }}")
    print()


if __name__ == "__main__":
    main()
