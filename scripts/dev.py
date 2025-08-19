#!/usr/bin/env python3

import argparse
import os
import subprocess
import sys
from pathlib import Path

# Check Python version
if sys.version_info < (3, 8):
    print("Error: Python 3.8 or higher is required.")
    print("Current version:", sys.version)
    print("Please install a newer version of Python.")
    sys.exit(1)

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent.absolute()
BACKEND_DIR = PROJECT_ROOT / "backend"
MOBILE_DIR = PROJECT_ROOT / "mobile"
INFRASTRUCTURE_DIR = PROJECT_ROOT / "infrastructure"


def run_command(command, cwd=None):
    """Run a shell command and print output."""
    print(f"Running: {' '.join(command)}")
    try:
        process = subprocess.run(
            command,
            cwd=cwd,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        print(process.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(e.stdout)
        return False


def setup_backend():
    """Set up the backend environment."""
    print("\n=== Setting up backend environment ===")
    
    # Create a virtual environment if it doesn't exist
    venv_dir = BACKEND_DIR / "venv"
    if not venv_dir.exists():
        print("Creating virtual environment...")
        run_command([sys.executable, "-m", "venv", "venv"], cwd=BACKEND_DIR)
    
    # Determine the pip and python commands based on the OS
    if os.name == "nt":  # Windows
        pip_cmd = str(venv_dir / "Scripts" / "pip")
        python_cmd = str(venv_dir / "Scripts" / "python")
    else:  # Unix/Linux/Mac
        pip_cmd = str(venv_dir / "bin" / "pip")
        python_cmd = str(venv_dir / "bin" / "python")
    
    # Install dependencies
    print("Installing backend dependencies...")
    run_command([pip_cmd, "install", "-r", "requirements.txt"], cwd=BACKEND_DIR)
    
    return True


def setup_mobile():
    """Set up the mobile environment."""
    print("\n=== Setting up mobile environment ===")
    
    # Check if Flutter is installed
    try:
        subprocess.run(["flutter", "--version"], check=True, stdout=subprocess.PIPE)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: Flutter is not installed or not in PATH.")
        print("Please install Flutter: https://flutter.dev/docs/get-started/install")
        return False
    
    # Install Flutter dependencies
    print("Installing Flutter dependencies...")
    run_command(["flutter", "pub", "get"], cwd=MOBILE_DIR)
    
    return True


def start_backend():
    """Start the backend server."""
    print("\n=== Starting backend server ===")
    
    # Determine the python command based on the OS
    venv_dir = BACKEND_DIR / "venv"
    if os.name == "nt":  # Windows
        python_cmd = str(venv_dir / "Scripts" / "python")
    else:  # Unix/Linux/Mac
        python_cmd = str(venv_dir / "bin" / "python")
    
    # Start the backend server
    run_command([python_cmd, "run.py"], cwd=BACKEND_DIR)


def start_mobile():
    """Start the mobile app in development mode."""
    print("\n=== Starting mobile app ===")
    
    # Start the Flutter app
    run_command(["flutter", "run"], cwd=MOBILE_DIR)


def run_backend_tests():
    """Run backend tests."""
    print("\n=== Running backend tests ===")
    
    # Determine the python command based on the OS
    venv_dir = BACKEND_DIR / "venv"
    if os.name == "nt":  # Windows
        python_cmd = str(venv_dir / "Scripts" / "python")
    else:  # Unix/Linux/Mac
        python_cmd = str(venv_dir / "bin" / "python")
    
    # Run the tests
    run_command([python_cmd, "run_tests.py"], cwd=BACKEND_DIR)


def run_mobile_tests():
    """Run mobile tests."""
    print("\n=== Running mobile tests ===")
    
    # Run the Flutter tests
    run_command(["flutter", "test"], cwd=MOBILE_DIR)


def start_docker():
    """Start the Docker containers."""
    print("\n=== Starting Docker containers ===")
    
    # Check if Docker is installed
    try:
        subprocess.run(["docker", "--version"], check=True, stdout=subprocess.PIPE)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: Docker is not installed or not in PATH.")
        print("Please install Docker: https://docs.docker.com/get-docker/")
        return False
    
    # Check if Docker Compose is installed
    try:
        subprocess.run(["docker-compose", "--version"], check=True, stdout=subprocess.PIPE)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: Docker Compose is not installed or not in PATH.")
        print("Please install Docker Compose: https://docs.docker.com/compose/install/")
        return False
    
    # Start the Docker containers
    run_command(["docker-compose", "up", "-d"], cwd=INFRASTRUCTURE_DIR)


def stop_docker():
    """Stop the Docker containers."""
    print("\n=== Stopping Docker containers ===")
    
    # Stop the Docker containers
    run_command(["docker-compose", "down"], cwd=INFRASTRUCTURE_DIR)


def create_migration():
    """Create a new database migration."""
    print("\n=== Creating database migration ===")
    
    # Determine the python command based on the OS
    venv_dir = BACKEND_DIR / "venv"
    if os.name == "nt":  # Windows
        python_cmd = str(venv_dir / "Scripts" / "python")
    else:  # Unix/Linux/Mac
        python_cmd = str(venv_dir / "bin" / "python")
    
    # Create the migration
    run_command(
        [python_cmd, "-m", "app.db.migrations.create_initial_migration"],
        cwd=BACKEND_DIR
    )


def run_migrations():
    """Run database migrations."""
    print("\n=== Running database migrations ===")
    
    # Determine the python command based on the OS
    venv_dir = BACKEND_DIR / "venv"
    if os.name == "nt":  # Windows
        python_cmd = str(venv_dir / "Scripts" / "python")
    else:  # Unix/Linux/Mac
        python_cmd = str(venv_dir / "bin" / "python")
    
    # Run the migrations
    run_command(
        [python_cmd, "-m", "app.db.migrations.run_migrations"],
        cwd=BACKEND_DIR
    )


def main():
    parser = argparse.ArgumentParser(description="MediPulse development script")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # Setup commands
    setup_parser = subparsers.add_parser("setup", help="Set up the development environment")
    setup_parser.add_argument(
        "--backend", action="store_true", help="Set up the backend environment"
    )
    setup_parser.add_argument(
        "--mobile", action="store_true", help="Set up the mobile environment"
    )
    setup_parser.add_argument(
        "--all", action="store_true", help="Set up both backend and mobile environments"
    )
    
    # Start commands
    start_parser = subparsers.add_parser("start", help="Start the development servers")
    start_parser.add_argument(
        "--backend", action="store_true", help="Start the backend server"
    )
    start_parser.add_argument(
        "--mobile", action="store_true", help="Start the mobile app"
    )
    start_parser.add_argument(
        "--docker", action="store_true", help="Start the Docker containers"
    )
    
    # Test commands
    test_parser = subparsers.add_parser("test", help="Run tests")
    test_parser.add_argument(
        "--backend", action="store_true", help="Run backend tests"
    )
    test_parser.add_argument(
        "--mobile", action="store_true", help="Run mobile tests"
    )
    test_parser.add_argument(
        "--all", action="store_true", help="Run all tests"
    )
    
    # Docker commands
    docker_parser = subparsers.add_parser("docker", help="Docker commands")
    docker_parser.add_argument(
        "--start", action="store_true", help="Start the Docker containers"
    )
    docker_parser.add_argument(
        "--stop", action="store_true", help="Stop the Docker containers"
    )
    
    # Database commands
    db_parser = subparsers.add_parser("db", help="Database commands")
    db_parser.add_argument(
        "--create-migration", action="store_true", help="Create a new database migration"
    )
    db_parser.add_argument(
        "--run-migrations", action="store_true", help="Run database migrations"
    )
    
    args = parser.parse_args()
    
    if args.command == "setup":
        if args.all or (not args.backend and not args.mobile):
            setup_backend()
            setup_mobile()
        else:
            if args.backend:
                setup_backend()
            if args.mobile:
                setup_mobile()
    
    elif args.command == "start":
        if args.backend:
            start_backend()
        elif args.mobile:
            start_mobile()
        elif args.docker:
            start_docker()
        else:
            print("Please specify what to start: --backend, --mobile, or --docker")
    
    elif args.command == "test":
        if args.all or (not args.backend and not args.mobile):
            run_backend_tests()
            run_mobile_tests()
        else:
            if args.backend:
                run_backend_tests()
            if args.mobile:
                run_mobile_tests()
    
    elif args.command == "docker":
        if args.start:
            start_docker()
        elif args.stop:
            stop_docker()
        else:
            print("Please specify a Docker command: --start or --stop")
    
    elif args.command == "db":
        if args.create_migration:
            create_migration()
        elif args.run_migrations:
            run_migrations()
        else:
            print("Please specify a database command: --create-migration or --run-migrations")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()