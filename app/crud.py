from sqlalchemy.orm import Session
from . import models
from typing import List, Optional

def create_analysis(db: Session, title: Optional[str], summary: str, topics: List[str], sentiment: str, keywords: List[str], raw_text: str, confidence: Optional[str] = None) -> models.Analysis:
  obj = models.Analysis(
    title=title,
    summary=summary,
    topics=topics,
    sentiment=sentiment,
    keywords=keywords,
    raw_text=raw_text,
    confidence=confidence
  )
  db.add(obj)
  db.commit()
  db.refresh(obj)
  return obj

def search_by_topic_or_keyword(db: Session, term: str):
  term_like = f"%{term}%"
  # For simplicity use basic LIKE on JSON serialized columns stored as text
  return db.query(models.Analysis).filter(
    (models.Analysis.topics.cast(models.JSON).astext.ilike(term_like)) |
    (models.Analysis.keywords.cast(models.JSON).astext.ilike(term_like))
  ).all()
