from pydantic import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    openai_api_key: str
    database_url: str = "sqlite:///./data.db"

    class Config:
        # Always load .env from the project root
        env_file = str(Path(__file__).resolve().parent.parent / ".env")
        env_file_encoding = "utf-8"

settings = Settings()
