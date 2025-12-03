from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # App configuration
    app_name: str = "Smart Study Planner API"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # Database configuration
    database_url: str = "sqlite:///./study_planner.db"
    
    # JWT configuration
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    
    # CORS configuration
    allowed_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    
    class Config:
        env_file = ".env"


settings = Settings()