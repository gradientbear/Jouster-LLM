import openai
from typing import Tuple, List, Optional
from .config import settings

openai.api_key = settings.openai_api_key

class LLMError(Exception):
  pass

def analyze_with_openai(text: str) -> Tuple[str, List[str], str, Optional[str]]:
  """
  Calls OpenAI to get summary, topics and sentiment.
  Returns: (summary, topics (list of 3), sentiment, confidence)
  Raises LLMError on any failure.
  """
  if not text.strip():
    raise ValueError("Empty text provided")

  prompt = (
    "Given the following text, produce:\n"
    "1) a 1-2 sentence concise summary\n"
    "2) three key topics as a JSON array (strings)\n"
    "3) overall sentiment (positive, neutral, or negative)\n"
    "Return only valid JSON with keys: summary, topics, sentiment\n\n"
    f"Text:\n{text}\n\n"
  )

  try:
    # Using ChatCompletion-like API (instructions are generic - adapt if you prefer)
    resp = openai.ChatCompletion.create(
      model="gpt-4o-mini", # If unavailable, the environment user will replace with a supported model like gpt-4 or gpt-3.5
      messages=[{"role": "user", "content": prompt}],
      temperature=0.2,
      max_tokens=300,
    )
    content = resp["choices"][0]["message"]["content"].strip()
  except Exception as e:
    raise LLMError(f"OpenAI error: {e}")

  # Try to parse JSON in content. We'll be tolerant: search for first '{' and parse
  import json
  try:
    # if content contains code fences, strip them
    if content.startswith("```"):
        # Remove code fences
        content = "\n".join(line for line in content.splitlines() if not line.strip().startswith("```"))
    # find first { and last }
    start = content.find("{")
    end = content.rfind("}")
    if start == -1 or end == -1:
        # As fallback, try to interpret lines
        raise ValueError("No JSON object found in LLM response")
    json_str = content[start:end+1]
    data = json.loads(json_str)
    summary = data.get("summary", "").strip()
    topics = data.get("topics", [])
    sentiment = data.get("sentiment", "").strip().lower()
    # optional confidence if provided
    confidence = data.get("confidence", None)
    # normalize topics to list of strings (max 3)
    if isinstance(topics, str):
        # maybe comma-separated
        topics = [t.strip() for t in topics.split(",") if t.strip()]
    topics = list(map(str, topics))[:3]
    if sentiment not in ("positive", "neutral", "negative"):
        # try simple heuristics
        sentiment = "neutral"
    return summary, topics, sentiment, confidence
  except Exception as e:
    raise LLMError(f"Failed to parse LLM output: {e}")
