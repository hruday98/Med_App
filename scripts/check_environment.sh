#!/bin/bash

echo "===== MediPulse Environment Check ====="
echo ""

# Check for Python installation
echo "Checking for Python installation..."
if command -v python3 &> /dev/null; then
    echo "[OK] Python is installed."
    python3 --version
    echo ""
else
    echo "[ERROR] Python is not installed or not in PATH."
    echo "Please install Python from https://www.python.org/downloads/"
    echo ""
fi

# Check for Flutter installation
echo "Checking for Flutter installation..."
if command -v flutter &> /dev/null; then
    echo "[OK] Flutter is installed."
    flutter --version | grep "Flutter\|Channel" | head -n 2
    echo ""
else
    echo "[ERROR] Flutter is not installed or not in PATH."
    echo "Please install Flutter from https://flutter.dev/docs/get-started/install"
    echo ""
fi

# Check for Docker installation
echo "Checking for Docker installation..."
if command -v docker &> /dev/null; then
    echo "[OK] Docker is installed."
    docker --version
    echo ""
else
    echo "[ERROR] Docker is not installed or not in PATH."
    echo "Please install Docker from https://www.docker.com/products/docker-desktop"
    echo ""
fi

# Check for Docker Compose installation
echo "Checking for Docker Compose installation..."
if command -v docker-compose &> /dev/null; then
    echo "[OK] Docker Compose is installed."
    docker-compose --version
    echo ""
else
    echo "[WARNING] Docker Compose is not installed or not in PATH."
    echo "This might be fine if you're using Docker Desktop which includes Docker Compose."
    echo ""
fi

# Check for .env file
echo "Checking for environment configuration..."
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

if [ ! -f "$PROJECT_ROOT/infrastructure/.env" ]; then
    echo "[WARNING] .env file not found in infrastructure directory."
    echo "Please copy .env.example to .env and update the values."
    echo ""
    echo "Creating .env file from .env.example..."
    cp "$PROJECT_ROOT/infrastructure/.env.example" "$PROJECT_ROOT/infrastructure/.env" 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "[OK] Created .env file from .env.example. Please update the values as needed."
    else
        echo "[ERROR] Failed to create .env file."
    fi
    echo ""
else
    echo "[OK] .env file exists."
    echo ""
fi

echo "===== Environment Check Complete ====="
echo ""
echo "If you see any errors above, please fix them before continuing."
echo "For more information, see the setup guide at docs/setup_guide.md"
echo ""