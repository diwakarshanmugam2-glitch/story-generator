@echo off
setlocal enabledelayedexpansion

echo ===========================================
echo   MuseAI Story ^& Image Generator
echo ===========================================
echo.

:: Check for Python or Python Launcher
set PYTHON_CMD=python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    py --version >nul 2>&1
    if !errorlevel! equ 0 (
        set PYTHON_CMD=py
    ) else (
        echo [ERROR] Python was not found on your system.
        echo Please install it from https://www.python.org/
        pause
        exit /b
    )
)

echo [INFO] Using !PYTHON_CMD! to run the application.

:: Check and install Flask
echo [INFO] Checking dependencies...
!PYTHON_CMD! -m pip install flask >nul 2>&1

echo [INFO] Starting the application...
echo.
echo [URL] Open your browser and go to: http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server.
echo.

!PYTHON_CMD! app.py
pause
