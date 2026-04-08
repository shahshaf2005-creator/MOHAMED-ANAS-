# AI Legal Research Assistant - Quick Start Script for PowerShell
# Run: powershell -ExecutionPolicy Bypass -File setup.ps1

Write-Host ""
Write-Host "====================================" -ForegroundColor Cyan
Write-Host "   Legal AI Assistant Setup" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[1/4] Python version: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python is not installed or not in PATH" -ForegroundColor Red
    Exit 1
}

# Create virtual environment if it doesn't exist
if (-Not (Test-Path "venv")) {
    Write-Host "[2/4] Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
} else {
    Write-Host "[2/4] Virtual environment already exists" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "[3/4] Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Install/upgrade dependencies
Write-Host "[4/4] Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt -q

Write-Host ""
Write-Host "====================================" -ForegroundColor Cyan
Write-Host "    Setup Complete!" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor Green
Write-Host ""
Write-Host "1. Set your OpenAI API key (in PowerShell):" -ForegroundColor White
Write-Host "   `$env:OPENAI_API_KEY = 'your-api-key-here'" -ForegroundColor Cyan
Write-Host ""
Write-Host "2. In Terminal 1, run the backend:" -ForegroundColor White
Write-Host "   python backend.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. In Terminal 2, run the frontend:" -ForegroundColor White
Write-Host "   streamlit run frontend.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. Open your browser to http://localhost:8501" -ForegroundColor White
Write-Host ""
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""
