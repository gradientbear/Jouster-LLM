# LLM Knowledge Extractor

A small prototype that accepts unstructured text, runs an LLM (OpenAI) to produce a 1-2 sentence summary and structured metadata, extracts keywords with spaCy, stores results in SQLite, and exposes a REST API.

## Features
- `POST /analyze` — process text, store analysis, return JSON
- `GET /search?topic=xyz` — find analyses where `topics` or `keywords` match
- Robustness:
  - Handles empty input (400)
  - Graceful LLM failures (returns error message)
- Dockerized
- Unit tests with pytest (OpenAI calls are mocked)

## Design choices (3–5 sentence)
I used FastAPI for a concise, typed HTTP API and SQLAlchemy (sync) with SQLite for a lightweight persistence layer that’s easy to run locally and in Docker. spaCy performs POS-tagging to reliably select the top three noun keywords; OpenAI is wrapped in a small client that centralizes error handling and allows mocking in tests. Project structure separates concerns (API, DB, LLM, NLP, CRUD), making it easy to extend or swap components later.

## Setup & run (local)
1. Set environment variables (example):
```bash
export OPENAI_API_KEY="sk-..."
export DATABASE_URL="sqlite:///./data.db"
```
2. OR in .env
OPENAI_API_KEY=.....

3. Run App
```bash
uvicorn app.main:app --reload
```

4. Make a POST request to /analyze with JSON body:
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "OpenAI released a new model today. Developers are excited about its features."}'
```

5. Make a GET request to /search?topic=xyz:
```bash
curl "http://localhost:8000/search?topic=openai"
```