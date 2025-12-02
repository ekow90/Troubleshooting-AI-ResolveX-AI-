# utils/file_manager.py
import pandas as pd
import numpy as np
from models.faiss_index import save_index, load_index
import os

def read_raw_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

def save_clean_csv(df, path: str):
    df.to_csv(path, index=False)

def save_embeddings(embeddings: np.ndarray, path: str):
    np.save(path, embeddings)

def load_embeddings(path: str):
    return np.load(path)

def save_faiss(index, path: str):
    save_index(index, path)

def load_faiss(path: str):
    return load_index(path)
