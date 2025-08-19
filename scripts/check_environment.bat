@echo off
setlocal

echo ===== MediPulse Environment Check =====
echo.

:: Check for Python installation
echo Checking for Python installation...
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
) else (
    echo [OK] Python is installed.
    for /f "tokens=*" %%i in ('python --version') do echo       %%i
    echo.
)

:: Check for Flutter installation
echo Checking for Flutter installation...
flutter --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Flutter is not installed or not in PATH.
    echo Please install Flutter from https://flutter.dev/docs/get-started/install
    echo.
) else (
    echo [OK] Flutter is installed.
    for /f "tokens=*" %%i in ('flutter --version 2^>^&1 ^| findstr "Flutter Channel"') do echo       %%i
    echo.
)

:: Check for Docker installation
echo Checking for Docker installation...
docker --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Docker is not installed or not in PATH.
    echo Please install Docker Desktop from https://www.docker.com/products/docker-desktop
    echo.
) else (
    echo [OK] Docker is installed.
    for /f "tokens=*" %%i in ('docker --version') do echo       %%i
    echo.
)

:: Check for Docker Compose installation
echo Checking for Docker Compose installation...
docker-compose --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [WARNING] Docker Compose is not installed or not in PATH.
    echo This might be fine if you're using Docker Desktop which includes Docker Compose.
    echo.
) else (
    echo [OK] Docker Compose is installed.
    for /f "tokens=*" %%i in ('docker-compose --version') do echo       %%i
    echo.
)

:: Check for .env file
echo Checking for environment configuration...
if not exist "%~dp0..\infrastructure\.env" (
    echo [WARNING] .env file not found in infrastructure directory.
    echo Please copy .env.example to .env and update the values.
    echo.
    echo Creating .env file from .env.example...
    copy "%~dp0..\infrastructure\.env.example" "%~dp0..\infrastructure\.env" >nul
    if %ERRORLEVEL% equ 0 (
        echo [OK] Created .env file from .env.example. Please update the values as needed.
    ) else (
        echo [ERROR] Failed to create .env file.
    )
    echo.
) else (
    echo [OK] .env file exists.
    echo.
)

echo ===== Environment Check Complete =====
echo.
echo If you see any errors above, please fix them before continuing.
echo For more information, see the setup guide at docs/setup_guide.md
echo.

endlocal