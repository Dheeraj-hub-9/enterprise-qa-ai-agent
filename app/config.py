from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Enterprise QA Automation AI Agent"
    environment: str = "development"
    secret_key: str = "unsafe-development-secret-change-me"
    access_token_expire_minutes: int = 30
    database_url: str = "sqlite:///./qa_agent.db"
    openai_api_key: str | None = None
    llm_model: str = "gpt-4o-mini"
    chroma_path: str = "./.chroma"
    cors_origins: str = "http://localhost:3000"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    @property
    def allowed_origins(self):
        return [x.strip() for x in self.cors_origins.split(",") if x.strip()]

@lru_cache
def get_settings():
    return Settings()
