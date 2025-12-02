# models/nlp_preprocess.py
from typing import List
import os

nlp = None

def ensure_spacy_model():
    global nlp
    if nlp is None:
        import spacy
        import subprocess, sys
        try:
            nlp = spacy.load("en_core_web_sm", disable=["parser", "ner"])
        except OSError:
            print("Downloading spaCy model en_core_web_sm ...")
            subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
            nlp = spacy.load("en_core_web_sm", disable=["parser", "ner"])

def simple_clean(text: str) -> str:
    """
    Lowercase, remove non-alpha tokens, remove stopwords, lemmatize.
    """
    if nlp is None:
        ensure_spacy_model()
    doc = nlp(text.lower())
    tokens = [tok.lemma_ for tok in doc if (tok.is_alpha and not tok.is_stop)]
    return " ".join(tokens)

def batch_clean(texts: List[str]) -> List[str]:
    if nlp is None:
        ensure_spacy_model()
    docs = nlp.pipe([t.lower() for t in texts], batch_size=32)
    out = []
    for doc in docs:
        tokens = [tok.lemma_ for tok in doc if (tok.is_alpha and not tok.is_stop)]
        out.append(" ".join(tokens))
    return out
