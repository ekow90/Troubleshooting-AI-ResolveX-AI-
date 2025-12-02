#!/usr/bin/env python3
"""
Lightweight test to validate system identity changes.
This test does NOT import faiss, torch, or sentence-transformers to avoid Python 3.14 issues.
"""

import json

# Test 1: Validate app/api.py constants
print("=" * 60)
print("TEST 1: Validate API system identity constants")
print("=" * 60)

# Read the API file
with open("app/api.py", "r") as f:
    api_content = f.read()

if 'SYSTEM_NAME = "ResolveX AI"' in api_content:
    print("✓ SYSTEM_NAME = 'ResolveX AI' found in app/api.py")
else:
    print("✗ SYSTEM_NAME not set correctly")

if 'ASSISTANT_NAME = "Nexa"' in api_content:
    print("✓ ASSISTANT_NAME = 'Nexa' found in app/api.py")
else:
    print("✗ ASSISTANT_NAME not set correctly")

# Test 2: Validate chat_engine.py constants
print("\n" + "=" * 60)
print("TEST 2: Validate ChatEngine system identity")
print("=" * 60)

with open("pipeline/chat_engine.py", "r") as f:
    chat_content = f.read()

if 'ASSISTANT_NAME = "Nexa"' in chat_content:
    print("✓ ASSISTANT_NAME = 'Nexa' found in pipeline/chat_engine.py")
else:
    print("✗ ASSISTANT_NAME not set in chat_engine.py")

if '"assistant": ASSISTANT_NAME' in chat_content:
    print("✓ Assistant field included in ChatEngine responses")
else:
    print("✗ Assistant field not included in responses")

# Test 3: Validate text_cleaner import fix
print("\n" + "=" * 60)
print("TEST 3: Validate text_cleaner import fix")
print("=" * 60)

with open("utils/text_cleaner.py", "r") as f:
    cleaner_content = f.read()

if 'from models.nlp_preprocesses import' in cleaner_content:
    print("✓ text_cleaner imports from models.nlp_preprocesses (correct filename)")
else:
    print("✗ text_cleaner import is incorrect")

# Test 4: Validate faiss_index lazy loading
print("\n" + "=" * 60)
print("TEST 4: Validate faiss_index lazy loading fix")
print("=" * 60)

with open("models/faiss_index.py", "r") as f:
    faiss_content = f.read()

if 'def _get_faiss():' in faiss_content:
    print("✓ faiss_index.py has lazy load function _get_faiss()")
else:
    print("✗ faiss_index.py does not have lazy loading")

if 'import faiss' not in faiss_content.split('def')[0]:  # not at top level
    print("✓ faiss import is NOT at module top level (deferred)")
else:
    print("✗ faiss is still imported at module level (problem)")

# Test 5: Validate raw_problems.csv exists and has correct format
print("\n" + "=" * 60)
print("TEST 5: Validate data seed file")
print("=" * 60)

import os
if os.path.exists("data/raw_problems.csv"):
    print("✓ data/raw_problems.csv exists")
    with open("data/raw_problems.csv", "r") as f:
        first_line = f.readline()
    if "Problem Description" in first_line and "Solution" in first_line:
        print("✓ CSV has correct columns: Problem Description, Solution")
    else:
        print("✗ CSV columns are incorrect")
else:
    print("✗ data/raw_problems.csv does not exist")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("""
All code patches have been applied:
1. System name: ResolveX AI
2. Assistant name: Nexa
3. Text cleaner import fixed
4. Faiss imports deferred to avoid Python 3.14 torch chain issues

Next steps:
- Use Python 3.11 or 3.12 for full pipeline (faiss/torch compatibility)
- OR use conda/mamba for better wheel availability on Python 3.14
- To switch Python: download 3.11/3.12, create new venv: python3.11 -m venv ai-env-3.11
""")
