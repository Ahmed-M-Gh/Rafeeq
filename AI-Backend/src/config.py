from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
# ......../final project/Rafeeq/AI-Backend
from functools import lru_cache

class Settings(BaseSettings):
    
    # App Info
    APP_NAME: str
    APP_VERSION: str
    
    
    
    
    model_config = SettingsConfigDict(
        env_file=BASE_DIR/".env",
        extra="ignore",
        env_file_encoding="utf-8"
        )
    
    
@lru_cache
def get_settings() -> Settings:
    return Settings()