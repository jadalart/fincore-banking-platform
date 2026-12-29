from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

SERVICE_DIR = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    service_name: str = "auth-service"
    environment: str = "development"
    api_version: str = "v1"

    model_config = SettingsConfigDict(
        env_file=SERVICE_DIR / ".env",
        extra="ignore",
    )


settings = Settings()