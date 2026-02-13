@echo off
REM Setup script for Expert Book Project (Windows)

echo ==========================================
echo Expert Book Project - Setup Script
echo ==========================================
echo.

REM Check Python version
echo Checking Python version...
python --version

if errorlevel 1 (
    echo Error: Python is not installed. Please install Python 3.8 or higher.
    exit /b 1
)

echo.
echo Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo Error: Failed to create virtual environment.
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing dependencies (this may take a few minutes)...
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies.
    exit /b 1
)

echo.
echo ==========================================
echo Setup completed successfully!
echo ==========================================
echo.
echo To activate the virtual environment, run:
echo   venv\Scripts\activate
echo.
echo To start the project:
echo   Option 1: python main_api.py        (Start API server)
echo   Option 2: python cli_interface.py   (Interactive CLI)
echo.
pause
