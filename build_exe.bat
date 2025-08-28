@echo off
echo ========================================
echo Windows Cleanup Utility - EXE Builder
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

echo Python found. Installing PyInstaller...
echo.

:: Install PyInstaller if not already installed
pip install pyinstaller

echo.
echo ========================================
echo Building executable...
echo ========================================
echo.

:: Create executable with optimized settings
pyinstaller --onefile ^
            --windowed ^
            --name "WindowsCleanupUtility" ^
            --icon=icon.ico ^
            --add-data "requirements.txt;." ^
            --hidden-import=tkinter ^
            --hidden-import=psutil ^
            --hidden-import=send2trash ^
            --hidden-import=schedule ^
            --hidden-import=json ^
            --hidden-import=threading ^
            --hidden-import=datetime ^
            --hidden-import=pathlib ^
            --hidden-import=winreg ^
            --hidden-import=tempfile ^
            --hidden-import=shutil ^
            --hidden-import=os ^
            --hidden-import=time ^
            cleanup_utility.py

echo.
echo ========================================
echo Build completed!
echo ========================================
echo.
echo Your executable is located in: dist\WindowsCleanupUtility.exe
echo.
echo To distribute:
echo 1. Copy WindowsCleanupUtility.exe from the dist folder
echo 2. Share the .exe file with users
echo 3. Users can run it without Python installed
echo.
echo Note: The executable may take a moment to start on first run
echo.
pause
