@echo off
REM Quick start script for API server (Windows)

echo ==========================================
echo Starting Expert Book API Server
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

echo Starting FastAPI server...
echo API will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo ==========================================
echo.

python main_api.py
