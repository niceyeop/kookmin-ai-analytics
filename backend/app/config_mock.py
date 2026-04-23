from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "국민일보 AI 분석툴 [테스트 모드]"
    APP_VERSION: str = "1.0.0-mock"
    DEBUG: bool = True
    DATABASE_URL: str = "sqlite+aiosqlite:///./test.db"
    REDIS_URL: str = ""
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "mock"
    GOOGLE_GEMINI_API_KEY: str = ""
    GOOGLE_GEMINI_MODEL: str = "mock"
    AI_PROVIDER: str = "mock"
    GCP_PROJECT_ID: str = ""
    GCP_CREDENTIALS_PATH: str = ""
    GA4_PROPERTY_ID: str = ""
    BIGQUERY_DATASET: str = ""
    NAVER_CP_BASE_URL: str = ""
    NAVER_CP_API_KEY: str = ""
    CMS_API_BASE_URL: str = ""
    CMS_API_KEY: str = ""
    MCP_SERVER_PORT: int = 8001

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
