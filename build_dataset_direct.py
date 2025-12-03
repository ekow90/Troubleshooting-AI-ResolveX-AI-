#!/usr/bin/env python
"""Build cleaned dataset directly."""

import pandas as pd
import os

RAW = "data/raw_problems.csv"
CLEAN = "data/cleaned_problems.csv"

print(f"Reading {RAW}...")
df = pd.read_csv(RAW)
print(f"  -> {len(df)} rows, columns: {list(df.columns)}")

# Expect columns: Problem Description, Solution
if 'Problem Description' not in df.columns:
    print("  ERROR: 'Problem Description' column not found!")
    print(f"  Available: {list(df.columns)}")
    exit(1)

texts = df["Problem Description"].fillna("").astype(str).tolist()
print(f"  -> {len(texts)} problem descriptions")

# Simple cleaning: lowercase, strip whitespace
df["clean_problem"] = [t.lower().strip() for t in texts]

print(f"Writing {CLEAN}...")
df.to_csv(CLEAN, index=False)
print(f"  -> File exists: {os.path.exists(CLEAN)}, size: {os.path.getsize(CLEAN)} bytes")
