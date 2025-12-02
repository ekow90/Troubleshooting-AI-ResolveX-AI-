# setup_resolvex.ps1
# Complete setup: download Python 3.11, create venv, install packages, run pipeline

Write-Host "======================================================" -ForegroundColor Cyan
Write-Host "ResolveX AI - Setup Script for Python 3.11" -ForegroundColor Cyan
Write-Host "======================================================" -ForegroundColor Cyan

$py311Installer = "$env:TEMP\python-3.11.10-amd64.exe"
$py311Url = "https://www.python.org/ftp/python/3.11.10/python-3.11.10-amd64.exe"

# Step 1: Download Python 3.11.10
Write-Host "`n[1/7] Downloading Python 3.11.10..." -ForegroundColor Yellow
try {
    Invoke-WebRequest -Uri $py311Url -OutFile $py311Installer -TimeoutSec 60
    Write-Host "OK: Downloaded" -ForegroundColor Green
}
catch {
    Write-Host "ERROR: Download failed" -ForegroundColor Red
    exit 1
}

# Step 2: Install Python 3.11
Write-Host "`n[2/7] Installing Python 3.11.10 (per-user)..." -ForegroundColor Yellow
Start-Process -FilePath $py311Installer -ArgumentList "/quiet","InstallAllUsers=0","PrependPath=1" -Wait -Verb RunAs
Write-Host "OK: Installer finished" -ForegroundColor Green

# Step 3: Verify Python 3.11
Write-Host "`n[3/7] Verifying Python 3.11.10..." -ForegroundColor Yellow
$py311 = "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311\python.exe"
if (-not (Test-Path $py311)) {
    $py311 = @(Get-ChildItem -Path "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python3*\python.exe" -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName)
    if (-not $py311) {
        Write-Host "ERROR: Python 3.11 not found" -ForegroundColor Red
        exit 1
    }
}
Write-Host "OK: Found Python at $py311" -ForegroundColor Green

# Step 4: Create venv
Write-Host "`n[4/7] Creating virtual environment..." -ForegroundColor Yellow
$venvPath = "ai-env-3.11"
& $py311 -m venv $venvPath
if (-not (Test-Path "$venvPath\Scripts\python.exe")) {
    Write-Host "ERROR: venv creation failed" -ForegroundColor Red
    exit 1
}
Write-Host "OK: venv created" -ForegroundColor Green

# Step 5: Install pip packages
Write-Host "`n[5/7] Upgrading pip..." -ForegroundColor Yellow
$pythonVenv = "$venvPath\Scripts\python.exe"
& $pythonVenv -m pip install --upgrade pip setuptools wheel
Write-Host "OK: pip upgraded" -ForegroundColor Green

# Step 6: Install requirements
Write-Host "`n[6/7] Installing packages from requirements.txt..." -ForegroundColor Yellow
& $pythonVenv -m pip install -r requirements.txt

# Step 7: Download spaCy model
Write-Host "`n[7/7] Downloading spaCy model..." -ForegroundColor Yellow
& $pythonVenv -m spacy download en_core_web_sm
Write-Host "OK: spaCy model downloaded" -ForegroundColor Green

# Run pipelines
Write-Host "`n======================================================" -ForegroundColor Cyan
Write-Host "Running pipeline scripts..." -ForegroundColor Cyan
Write-Host "======================================================" -ForegroundColor Cyan

Write-Host "`n[Pipeline 1/3] Building dataset..." -ForegroundColor Yellow
& $pythonVenv pipeline\build_dataset.py

Write-Host "`n[Pipeline 2/3] Creating embeddings..." -ForegroundColor Yellow
& $pythonVenv pipeline\build_embeddings.py

Write-Host "`n[Pipeline 3/3] Training FAISS index..." -ForegroundColor Yellow
& $pythonVenv pipeline\train_index.py

Write-Host "`n======================================================" -ForegroundColor Cyan
Write-Host "SETUP COMPLETE!" -ForegroundColor Green
Write-Host "======================================================" -ForegroundColor Cyan
Write-Host "`nTo start the API, run:" -ForegroundColor Cyan
Write-Host "$venvPath\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "python -m uvicorn app.api:app --reload --port 8000" -ForegroundColor White
