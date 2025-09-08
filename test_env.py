from pydantic import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
  openai_api_key: str

  class Config:
    env_file = str(Path(__file__).parent / ".env")
    env_file_encoding = "utf-8"

settings = Settings()
print("OPENAI_API_KEY =", settings.openai_api_key)
