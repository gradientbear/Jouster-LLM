import pytest
from unittest.mock import patch, MagicMock
from app import llm_client

# We'll patch openai.ChatCompletion.create
@pytest.fixture(autouse=True)
def patch_openai_create(monkeypatch):
    class DummyResp:
        def __init__(self, content):
            self.choices = [{"message": {"content": content}}]
        def __getitem__(self, item):
            if item == "choices":
                return self.choices
            raise KeyError
    def fake_create(model, messages, temperature, max_tokens):
        # craft a JSON-like string response
        content = '{"summary": "Short summary.", "topics": ["topic1", "topic2", "topic3"], "sentiment": "neutral"}'
        return {"choices": [{"message": {"content": content}}]}
    monkeypatch.setattr("openai.ChatCompletion.create", fake_create)
    yield

def test_analyze_with_openai_parses_json():
    s, topics, sentiment, confidence = llm_client.analyze_with_openai("Some text about apples and markets.")
    assert "Short summary" in s or isinstance(s, str)
    assert isinstance(topics, list) and len(topics) == 3
    assert sentiment in ("positive", "neutral", "negative")
