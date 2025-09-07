from typing import List, Optional
from pydantic import BaseModel

class AnalyzeRequest(BaseModel):
    text: str

class AnalysisResponse(BaseModel):
    id: int
    title: Optional[str]
    summary: str
    topics: List[str]
    sentiment: str
    keywords: List[str]
    raw_text: str
    confidence: Optional[str]
    created_at: Optional[str]

    class Config:
        orm_mode = True
