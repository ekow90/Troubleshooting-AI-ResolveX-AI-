#!/usr/bin/env python
"""Build FAISS index directly."""

import numpy as np
import faiss
import os

print("Loading embeddings...")
embeddings = np.load('data/problem_embeddings.npy')
print(f"  -> Shape: {embeddings.shape}, dtype: {embeddings.dtype}")

# Normalize for cosine similarity
print("Normalizing...")
faiss.normalize_L2(embeddings)

print("Building FAISS IndexFlatIP...")
dim = embeddings.shape[1]
index = faiss.IndexFlatIP(dim)
index.add(embeddings)
print(f"  -> Index built with {index.ntotal} vectors")

output_path = 'data/faiss_index.bin'
print(f"Saving to {output_path}...")
faiss.write_index(index, output_path)
print(f"  -> File exists: {os.path.exists(output_path)}, size: {os.path.getsize(output_path)} bytes")
