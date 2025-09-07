from pydantic import BaseSettings

class Settings(BaseSettings):
  openai_api_key: str
  database_url: str = "sqlite:///./data.db"

class Config:
  env_prefix = ""
  env_file = ".env"
  env_file_encoding = "utf-8"

settings = Settings()
