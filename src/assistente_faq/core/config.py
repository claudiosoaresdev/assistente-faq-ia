from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
      env_file=".env",
      env_file_encoding="utf-8"
    )

    gemini_api_key: SecretStr = SecretStr("")
    gemini_model: str = ""
    data_dir: Path = Path("data")

@lru_cache
def get_settings() -> Settings:
    return Settings()
