# app/api.py
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from pipeline.chat_engine import ChatEngine
from pipeline.troubleshoot import get_answer
from utils.web_scraper import fetch_questions, parse_question_to_pair
from utils.logger import get_logger
import uvicorn
import os

app = FastAPI(title="IT Troubleshooter API")
logger = get_logger("api")

chat = ChatEngine()

# System / assistant identity
SYSTEM_NAME = "ResolveX AI"
ASSISTANT_NAME = "Nexa"

class AskRequest(BaseModel):
    question: str

class TeachRequest(BaseModel):
    problem: str
    solution: str

@app.post("/ask")
def ask_question(req: AskRequest):
    out = chat.handle_message(req.question)
    return out

@app.post("/teach")
def teach(req: TeachRequest):
    out = chat.teach(req.problem, req.solution)
    return out

@app.post("/scrape_stackoverflow/")
def scrape_stackoverflow(tag: str = Form(...), pagesize: int = Form(5)):
    """
    Fetch recent questions for `tag` and return the parsed list.
    Use this to seed your dataset (manual curation recommended).
    """
    items = fetch_questions(tag=tag, pagesize=pagesize)
    pairs = [parse_question_to_pair(it) for it in items]
    return {"count": len(pairs), "pairs": pairs}

@app.get("/")
def root():
    return {"message": f"{ASSISTANT_NAME} ({SYSTEM_NAME}) is running. Use /ask and /teach endpoints."}

# optional: run
if __name__ == "__main__":
    uvicorn.run("app.api:app", host="0.0.0.0", port=8000, reload=True)
