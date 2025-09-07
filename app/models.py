from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.types import JSON
from datetime import datetime
from .database import Base

class Analysis(Base):
  __tablename__ = "analyses"

  id = Column(Integer, primary_key=True, index=True)
  title = Column(String, nullable=True)
  summary = Column(Text, nullable=False)
  topics = Column(JSON, nullable=False)        # list of 3 topics
  sentiment = Column(String, nullable=False)   # positive/neutral/negative
  keywords = Column(JSON, nullable=False)      # list of 3 nouns
  raw_text = Column(Text, nullable=False)
  confidence = Column(String, nullable=True)
  created_at = Column(DateTime, default=datetime.utcnow)
