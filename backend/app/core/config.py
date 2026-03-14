from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    environment: str = Field(default="local", description="Runtime environment name")
    openai_api_key: str | None = Field(default=None, description="API key for OpenAI-compatible models")
    database_url: str = Field(
        default="sqlite+aiosqlite:///./sppa.db",
        description="SQLAlchemy database URL",
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

