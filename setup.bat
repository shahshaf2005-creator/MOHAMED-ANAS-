@echo off
REM AI Legal Research Assistant - Quick Start Script for Windows

echo.
echo ====================================
echo    Legal AI Assistant Setup
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/4] Checking Python version...
python --version

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [2/4] Creating virtual environment...
    python -m venv venv
) else (
    echo [2/4] Virtual environment already exists
)

REM Activate virtual environment
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo [4/4] Installing dependencies...
pip install -r requirements.txt -q

echo.
echo ====================================
echo    Setup Complete!
echo ====================================
echo.
echo NEXT STEPS:
echo.
echo 1. Set your OpenAI API key:
echo    $env:OPENAI_API_KEY = "your-api-key-here"
echo.
echo 2. In Terminal 1, run the backend:
echo    python backend.py
echo.
echo 3. In Terminal 2, run the frontend:
echo    streamlit run frontend.py
echo.
echo 4. Open browser to http://localhost:8501
echo.
echo ====================================
echo.
pause
