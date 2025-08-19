@echo off
setlocal

echo ===== MediPulse Project Fix Script =====
echo.

:: Fix directory structure issues
echo Fixing directory structure issues...

if exist "%~dp0..\mobile\core" (
    echo Removing duplicate core directory...
    rd /s /q "%~dp0..\mobile\core"
    if %ERRORLEVEL% neq 0 (
        echo [WARNING] Failed to remove mobile\core directory. You may need to remove it manually.
    ) else (
        echo [OK] Removed mobile\core directory.
    )
)

if exist "%~dp0..\mobile\data" (
    echo Removing duplicate data directory...
    rd /s /q "%~dp0..\mobile\data"
    if %ERRORLEVEL% neq 0 (
        echo [WARNING] Failed to remove mobile\data directory. You may need to remove it manually.
    ) else (
        echo [OK] Removed mobile\data directory.
    )
)

if exist "%~dp0..\mobile\domain" (
    echo Removing duplicate domain directory...
    rd /s /q "%~dp0..\mobile\domain"
    if %ERRORLEVEL% neq 0 (
        echo [WARNING] Failed to remove mobile\domain directory. You may need to remove it manually.
    ) else (
        echo [OK] Removed mobile\domain directory.
    )
)

if exist "%~dp0..\mobile\presentation" (
    echo Removing duplicate presentation directory...
    rd /s /q "%~dp0..\mobile\presentation"
    if %ERRORLEVEL% neq 0 (
        echo [WARNING] Failed to remove mobile\presentation directory. You may need to remove it manually.
    ) else (
        echo [OK] Removed mobile\presentation directory.
    )
)

echo.
echo Directory structure fixed.
echo.

:: Check for Python installation
echo Checking for Python installation...
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    echo After installing Python, run scripts\check_environment.bat to verify your environment setup.
) else (
    echo [OK] Python is installed.
    for /f "tokens=*" %%i in ('python --version') do echo       %%i
    echo.
)

echo ===== Project Fix Complete =====
echo.
echo Please run scripts\check_environment.bat after fixing all issues to verify your environment setup.
echo.

endlocal