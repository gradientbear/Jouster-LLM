from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import List, Optional

from . import database, crud, llm_client, nlp_utils
from .schemas import AnalyzeRequest, AnalysisResponse
from .database import SessionLocal, init_db

# initialize DB (create tables)
init_db()

app = FastAPI(title="LLM Knowledge Extractor")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/analyze", response_model=AnalysisResponse)
def analyze(payload: AnalyzeRequest, db: Session = Depends(get_db)):
    text = payload.text or ""
    if not text.strip():
        raise HTTPException(status_code=400, detail="Text must not be empty.")

    # 1. call LLM (handle failures gracefully)
    try:
        summary, topics, sentiment, confidence = llm_client.analyze_with_openai(text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except llm_client.LLMError as e:
        # Do not crash — return error JSON with 502 Bad Gateway
        raise HTTPException(status_code=502, detail=f"LLM error: {e}")

    # 2. get keywords using spaCy
    keywords = nlp_utils.top_n_nouns(text, n=3)
    if len(keywords) < 3:
        # pad with empty strings to ensure 3 keywords
        keywords = keywords + [""] * (3 - len(keywords))

    # title attempt: take first line/first 70 chars
    title = text.strip().splitlines()[0][:200] if text.strip() else None

    # 3. persist
    obj = crud.create_analysis(db, title=title, summary=summary or "", topics=topics or [], sentiment=sentiment or "neutral", keywords=keywords, raw_text=text, confidence=str(confidence) if confidence else None)

    return obj

@app.get("/search", response_model=List[AnalysisResponse])
def search(topic: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    results = crud.search_by_topic_or_keyword(db, topic)
    return results

@app.get("/")
def root():
    return {"message": "LLM Knowledge Extractor. POST /analyze with {'text': '...'}"}
