#!/usr/bin/env powershell
# Quick install with local Python 3.14 (switch Python version later if needed)

Write-Output "Creating Python 3.14 venv (ai-env-3.14)..."
python -m venv ai-env-3.14

Write-Output "Activating venv and upgrading pip..."
& "ai-env-3.14\Scripts\python.exe" -m pip install --upgrade pip

Write-Output "Installing packages..."
& "ai-env-3.14\Scripts\python.exe" -m pip install -r requirements.txt --prefer-binary

Write-Output "Setup complete! Venv is at: ai-env-3.14"
Write-Output "To activate: .\ai-env-3.14\Scripts\Activate.ps1"
Write-Output "To run API: .\ai-env-3.14\Scripts\python.exe -m uvicorn app.api:app --reload --port 8000"
