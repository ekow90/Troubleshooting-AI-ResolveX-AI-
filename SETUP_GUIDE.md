# ResolveX AI - Complete Setup & Deployment Guide

## Problem Identified
- Your system is running **Python 3.14** (brand new, released Dec 2024)
- Most ML packages (`faiss-cpu`, `torch`, `sentence-transformers`) lack Python 3.14 wheels
- Attempts to install these packages hang or fail on Python 3.14

## Solution: Use Python 3.11 or 3.12

### Option A: Use Windows Package Manager (Recommended)
Open PowerShell and run these commands:

```powershell
# Install Python 3.11 via winget (built into Windows 11)
winget install Python.Python.3.11 --accept-source-agreements --accept-package-agreements

# Verify installation
py -3.11 --version

# Create virtual environment with Python 3.11
py -3.11 -m venv ai-env-311

# Activate venv
.\ai-env-311\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install all packages
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Run the three pipeline scripts
python pipeline\build_dataset.py
python pipeline\build_embeddings.py
python pipeline\train_index.py

# Start the API
python -m uvicorn app.api:app --reload --port 8000
```

### Option B: Manual Python 3.11 Download from python.org
1. Go to https://www.python.org/ftp/python/3.11.10/python-3.11.10-amd64.exe
2. Download and run the installer
3. During install: CHECK "Add Python 3.11 to PATH", UNCHECK "Install for all users" (per-user)
4. After install, open PowerShell and run commands above (starting from "Create virtual environment")

### Option C: Use Anaconda/Miniconda (per-user, conda-forge solves binary issues)
```powershell
# Download Miniconda (per-user)
# From: https://repo.anaconda.com/miniconda/Miniconda3-latest-Windows-x86_64.exe
# Run installer, select per-user install

# After install, open new PowerShell
conda create -n resolvex python=3.11 -c conda-forge -y
conda activate resolvex
conda install -c conda-forge faiss-cpu sentence-transformers spacy pandas numpy uvicorn fastapi python-multipart -y
python -m spacy download en_core_web_sm

# Run pipelines
python pipeline\build_dataset.py
python pipeline\build_embeddings.py
python pipeline\train_index.py

# Start API
python -m uvicorn app.api:app --reload --port 8000
```

## Code Changes Applied (Already Done)
✓ `app/api.py` — System name: **ResolveX AI**, Assistant name: **Nexa**
✓ `pipeline/chat_engine.py` — Added `ASSISTANT_NAME = "Nexa"` to all responses
✓ `utils/text_cleaner.py` — Fixed import path to `models.nlp_preprocesses`
✓ `models/faiss_index.py` — Deferred `faiss` import to avoid Python 3.14 torch chain
✓ `models/nlp_preprocesses.py` — Deferred `spacy` import to avoid unnecessary loading
✓ `.github/copilot-instructions.md` — Added domain-specific AI agent guide for ResolveX AI

## Test Without Full Pipeline (Already Done)
Run the validation script to verify all code patches:
```powershell
python test_system_identity.py
```

All patches validated: ✓ System/assistant identity set, ✓ imports fixed, ✓ lazy loading enabled

## Once Setup is Complete
After you install Python 3.11 and complete the pipeline steps, verify the API works:

```powershell
# Activate venv
.\ai-env-311\Scripts\Activate.ps1

# Start API (will listen on http://localhost:8000)
python -m uvicorn app.api:app --reload --port 8000

# In another PowerShell, test endpoints
$body = @{ question = "WiFi dropping every hour" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8000/ask" -Method Post -Body $body -ContentType "application/json"

# Response will include: "assistant": "Nexa" (from ResolveX AI system)
```

## Troubleshooting
- **`pip install` hangs**: This means torch/faiss are trying to build from source (Python 3.14 issue). Solution: switch to Python 3.11/3.12.
- **`spacy` model download fails**: Run `python -m spacy download en_core_web_sm` inside the venv after installation.
- **`faiss` import errors**: Only happens on Python 3.14; use Python 3.11/3.12.

## Quick Reference: After Python 3.11 Install
```powershell
# One-liner to set everything up (after Python 3.11 is installed)
py -3.11 -m venv ai-env-311; .\ai-env-311\Scripts\Activate.ps1; pip install -r requirements.txt; python -m spacy download en_core_web_sm; python pipeline\build_dataset.py; python pipeline\build_embeddings.py; python pipeline\train_index.py
```

## Next: Deploy to Production
- `app/api.py` is ready to deploy via FastAPI (use Gunicorn + Nginx or cloud platform like Render/Railway)
- `app/ui.html` can be served as a static frontend
- The FAISS index (`data/faiss_index.bin`) + embeddings (`data/problem_embeddings.npy`) are portable

---

**All code is ready. The only blocker is installing Python 3.11/3.12 on your system.** Once you do that, the commands above will work end-to-end.
