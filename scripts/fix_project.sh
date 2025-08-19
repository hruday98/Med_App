#!/bin/bash

echo "===== MediPulse Project Fix Script ====="
echo ""

# Fix directory structure issues
echo "Fixing directory structure issues..."

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

if [ -d "$PROJECT_ROOT/mobile/core" ]; then
    echo "Removing duplicate core directory..."
    rm -rf "$PROJECT_ROOT/mobile/core"
    if [ $? -eq 0 ]; then
        echo "[OK] Removed mobile/core directory."
    else
        echo "[WARNING] Failed to remove mobile/core directory. You may need to remove it manually."
    fi
fi

if [ -d "$PROJECT_ROOT/mobile/data" ]; then
    echo "Removing duplicate data directory..."
    rm -rf "$PROJECT_ROOT/mobile/data"
    if [ $? -eq 0 ]; then
        echo "[OK] Removed mobile/data directory."
    else
        echo "[WARNING] Failed to remove mobile/data directory. You may need to remove it manually."
    fi
fi

if [ -d "$PROJECT_ROOT/mobile/domain" ]; then
    echo "Removing duplicate domain directory..."
    rm -rf "$PROJECT_ROOT/mobile/domain"
    if [ $? -eq 0 ]; then
        echo "[OK] Removed mobile/domain directory."
    else
        echo "[WARNING] Failed to remove mobile/domain directory. You may need to remove it manually."
    fi
fi

if [ -d "$PROJECT_ROOT/mobile/presentation" ]; then
    echo "Removing duplicate presentation directory..."
    rm -rf "$PROJECT_ROOT/mobile/presentation"
    if [ $? -eq 0 ]; then
        echo "[OK] Removed mobile/presentation directory."
    else
        echo "[WARNING] Failed to remove mobile/presentation directory. You may need to remove it manually."
    fi
fi

echo ""
echo "Directory structure fixed."
echo ""

# Check for Python installation
echo "Checking for Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed or not in PATH."
    echo "Please install Python 3 using your package manager:"
    echo "  - For Ubuntu/Debian: sudo apt install python3"
    echo "  - For macOS: brew install python3"
    echo "  - For other systems: https://www.python.org/downloads/"
    echo ""
    echo "After installing Python, run scripts/check_environment.sh to verify your environment setup."
else
    echo "[OK] Python is installed."
    python3 --version
    echo ""
fi

echo "===== Project Fix Complete ====="
echo ""
echo "Please run scripts/check_environment.sh after fixing all issues to verify your environment setup."
echo ""