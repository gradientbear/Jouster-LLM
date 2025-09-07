from pydantic import BaseSettings

class Settings(BaseSettings):
  openai_api_key: str = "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"
  database_url: str = "sqlite:///./data.db"

class Config:
  env_prefix = ""
  env_file = ".env"
  env_file_encoding = "utf-8"

settings = Settings()
