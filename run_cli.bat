@echo off
REM Quick start script for CLI interface (Windows)

echo ==========================================
echo Starting Expert Book CLI Interface
echo ==========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found!
    echo Please run setup.bat first
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

python cli_interface.py
