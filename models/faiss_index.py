# models/faiss_index.py
import numpy as np
from typing import Tuple

INDEX = None
DIM = None

def _get_faiss():
    """Lazy import faiss to avoid triggering torch/thinc chain."""
    import faiss
    return faiss

def build_index(embeddings: np.ndarray):
    """
    Build and return an IndexFlatIP (cosine via normalized inner product).
    """
    global INDEX, DIM
    faiss = _get_faiss()
    DIM = embeddings.shape[1]
    # normalize embeddings first for cosine similarity
    faiss.normalize_L2(embeddings)
    index = faiss.IndexFlatIP(DIM)
    index.add(embeddings)
    INDEX = index
    return index

def add_embedding(index, emb: np.ndarray):
    """Add one or more normalized vectors to index"""
    faiss = _get_faiss()
    # ensure 2D
    arr = np.array(emb, dtype='float32')
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    faiss.normalize_L2(arr)
    index.add(arr)

def search(index, query_emb: np.ndarray, k: int = 5) -> Tuple[np.ndarray, np.ndarray]:
    """
    query_emb: shape (D,) or (1, D) or (N, D)
    returns (distances, indices)
    """
    faiss = _get_faiss()
    q = np.array(query_emb, dtype='float32')
    if q.ndim == 1:
        q = q.reshape(1, -1)
    faiss.normalize_L2(q)
    distances, indices = index.search(q, k)
    return distances, indices

def save_index(index, filepath: str):
    faiss = _get_faiss()
    faiss.write_index(index, filepath)

def load_index(filepath: str):
    faiss = _get_faiss()
    idx = faiss.read_index(filepath)
    return idx
