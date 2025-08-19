#!/bin/bash

# Get the directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH."
    echo "Please install Python: https://www.python.org/downloads/"
    echo ""
    echo "After installing Python, you can run scripts/check_environment.sh"
    echo "to verify your environment setup."
    exit 1
fi

# Run the Python packaging script with the provided arguments
python3 "${SCRIPT_DIR}/package.py" "$@"