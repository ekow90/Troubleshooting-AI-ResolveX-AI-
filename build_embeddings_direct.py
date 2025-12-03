#!/usr/bin/env python
"""Build embeddings directly without importing problematic modules."""

import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import os

print("Loading cleaned dataset...")
df = pd.read_csv('data/cleaned_problems.csv')
texts = df['clean_problem'].fillna('').astype(str).tolist()
print(f'  -> {len(texts)} rows loaded')

print("Loading embedding model (all-MiniLM-L6-v2)...")
model = SentenceTransformer('all-MiniLM-L6-v2')

print("Encoding texts...")
embeddings = model.encode(texts, convert_to_numpy=True, show_progress_bar=True)
print(f'  -> Embeddings shape: {embeddings.shape}')

# Normalize for FAISS/cosine similarity
embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
embeddings = embeddings.astype('float32')

output_path = 'data/problem_embeddings.npy'
print(f"Saving to {output_path}...")
np.save(output_path, embeddings)
print(f'  -> Done. File exists: {os.path.exists(output_path)}')
