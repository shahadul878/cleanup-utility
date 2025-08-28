@echo off
echo ========================================
echo Windows Cleanup Utility - Installer
echo ========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Python found. Installing dependencies...
echo.

:: Install required packages
echo Installing psutil...
pip install psutil==5.9.6

echo Installing send2trash...
pip install send2trash==1.8.2

echo Installing schedule...
pip install schedule==1.2.0

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo To run the Windows Cleanup Utility:
echo 1. Double-click cleanup_utility.py
echo 2. Or run: python cleanup_utility.py
echo.
echo Note: Run as Administrator for full functionality
echo.
pause
