# utils/text_cleaner.py
from models.nlp_preprocesses import simple_clean, batch_clean

def clean_text(text: str) -> str:
    return simple_clean(text)

def clean_list(texts):
    return batch_clean(texts)
