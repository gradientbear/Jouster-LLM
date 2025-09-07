import openai
from typing import Tuple, List, Optional
from .config import settings

openai.api_key = settings.openai_api_key

class LLMError(Exception):
    pass

def analyze_with_openai(text: str) -> Tuple[str, List[str], str, Optional[str]]:
    """
    Calls OpenAI to get summary, topics, sentiment.
    Returns: (summary, topics (list of 3), sentiment, confidence)
    """
    if not text.strip():
        raise ValueError("Empty text provided")

    prompt = (
        "Given the following text, produce:\n"
        "1) a 1–2 sentence concise summary\n"
        "2) three key topics as a JSON array (strings)\n"
        "3) overall sentiment (positive, neutral, or negative)\n"
        "Return only valid JSON with keys: summary, topics, sentiment\n\n"
        f"Text:\n{text}\n\n"
    )

    try:
        resp = openai.chat.completions.create(
            model="gpt-3.5-turbo",  # or gpt-4 if you have access
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )
        content = resp.choices[0].message.content
    except Exception as e:
        raise LLMError(f"OpenAI error: {e}")

    # parse JSON from content
    import json
    try:
        # remove code fences if any
        if content.startswith("```"):
            content = "\n".join(line for line in content.splitlines() if not line.strip().startswith("```"))
        start = content.find("{")
        end = content.rfind("}")
        if start == -1 or end == -1:
            raise ValueError("No JSON object found in LLM response")
        data = json.loads(content[start:end+1])
        summary = data.get("summary", "").strip()
        topics = data.get("topics", [])[:3]
        sentiment = data.get("sentiment", "").strip().lower()
        confidence = data.get("confidence", None)
        return summary, topics, sentiment, confidence
    except Exception as e:
        raise LLMError(f"Failed to parse LLM output: {e}")
