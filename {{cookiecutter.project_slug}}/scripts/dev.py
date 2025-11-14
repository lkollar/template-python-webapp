#!/usr/bin/env python3
"""Development server manager.

Runs both backend and frontend servers concurrently with colored output.
"""

import os
import signal
import subprocess
import sys
from pathlib import Path
from threading import Thread

# ANSI color codes
BLUE = "\033[34m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
RESET = "\033[0m"
BOLD = "\033[1m"


def print_colored(prefix: str, message: str, color: str) -> None:
    """Print a colored message with a prefix."""
    print(f"{color}{BOLD}[{prefix}]{RESET} {message}", flush=True)


def stream_output(process: subprocess.Popen, prefix: str, color: str) -> None:
    """Stream output from a process with colored prefix."""
    if process.stdout is None:
        return

    for line in iter(process.stdout.readline, ""):
        if line:
            print_colored(prefix, line.rstrip(), color)


def main() -> None:
    """Run both development servers."""
    # Change to project root
    project_root = Path(__file__).parent.parent
    os.chdir(project_root)

    print_colored("dev", "Starting development servers with hot reload...", YELLOW)
    print_colored("dev", f"Backend:  http://localhost:{{ cookiecutter.backend_port }} (auto-reload enabled)", YELLOW)
    print_colored("dev", f"Frontend: http://localhost:{{ cookiecutter.frontend_port }} (HMR enabled)", YELLOW)
    print_colored("dev", "Press Ctrl+C to stop", YELLOW)
    print()

    # Start backend server
    backend_cmd = [
        "uv",
        "run",
        "uvicorn",
        "app.main:app",
        "--reload",
        "--host",
        "0.0.0.0",
        "--port",
        "{{ cookiecutter.backend_port }}",
    ]
    backend_process = subprocess.Popen(
        backend_cmd,
        cwd=project_root / "backend",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )

    # Start frontend server
    frontend_cmd = ["npm", "run", "dev"]
    frontend_process = subprocess.Popen(
        frontend_cmd,
        cwd=project_root / "frontend",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )

    # Stream output in separate threads
    backend_thread = Thread(
        target=stream_output,
        args=(backend_process, "backend", BLUE),
        daemon=True,
    )
    frontend_thread = Thread(
        target=stream_output,
        args=(frontend_process, "frontend", GREEN),
        daemon=True,
    )

    backend_thread.start()
    frontend_thread.start()

    # Handle shutdown
    def shutdown(signum, frame):
        print()
        print_colored("dev", "Shutting down servers...", YELLOW)
        backend_process.terminate()
        frontend_process.terminate()
        try:
            backend_process.wait(timeout=5)
            frontend_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            backend_process.kill()
            frontend_process.kill()
        print_colored("dev", "Servers stopped", YELLOW)
        sys.exit(0)

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    # Wait for processes
    try:
        backend_process.wait()
        frontend_process.wait()
    except KeyboardInterrupt:
        shutdown(None, None)


if __name__ == "__main__":
    main()
