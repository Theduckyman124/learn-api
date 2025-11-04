from pydantic_settings import BaseSettings
from functools import lru_cache
from pathlib import Path

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI Template"
    DEBUG: bool = False
    VERSION: str = "1.0.0"
    API_PREFIX: str = ""
    
    # Database settings
    DATABASE_URL: str
    
    # CORS settings
    BACKEND_CORS_ORIGINS: list = ["*"]

    # JSON web token settings
    SECRET_KEY: str
    ALGORITHM: str 
    ACCESS_TOKEN_EXPIRE_MINUTES: int 
    REFRESH_TOKEN_EXPIRE_DAYS: int 

    class Config:
        case_sensitive = True
        env_file = ".env"
BASE_DIR = Path('/app').resolve().parent.parent  # trỏ lên thư mục app/
ENV_PATH = BASE_DIR.parent / ".env"                # trỏ ra ngoài app/ tới .env

class Setting(BaseSettings):
    SECRET_KEY: str
    ALGORITHM: str 
    ACCESS_TOKEN_EXPIRE_MINUTES: int 
    REFRESH_TOKEN_EXPIRE_DAYS: int 

    class Config:
        env_file = ENV_PATH  

@lru_cache()
def get_settings() -> Settings:
    return Settings()

@lru_cache()
def get_setting() -> Setting:
    return Setting()