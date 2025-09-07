import json
import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)

def fake_llm(*args, **kwargs):
    # Return a simple parsed tuple (summary, topics, sentiment, confidence)
    return ("A brief summary.", ["topic1", "topic2", "topic3"], "neutral", "0.9")

@patch("app.llm_client.analyze_with_openai", side_effect=fake_llm)
def test_analyze_endpoint(mock_llm):
    payload = {"text": "This is a test text about testing and apples."}
    resp = client.post("/analyze", json=payload)
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert "summary" in data
    assert len(data["keywords"]) == 3

@patch("app.llm_client.analyze_with_openai", side_effect=Exception("LLM failure"))
def test_analyze_llm_failure(mock_llm):
    payload = {"text": "This should trigger an LLM failure."}
    resp = client.post("/analyze", json=payload)
    # our endpoint maps LLM failures to 502
    assert resp.status_code == 502
