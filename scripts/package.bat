@echo off
setlocal

REM Get the directory of this script
set SCRIPT_DIR=%~dp0

REM Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    echo After installing Python, you can run scripts\check_environment.bat
    echo to verify your environment setup.
    exit /b 1
)

REM Run the Python packaging script with the provided arguments
python "%SCRIPT_DIR%package.py" %*

endlocal