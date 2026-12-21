from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")

    database_url: str = "postgresql+asyncpg://app:app@localhost:5432/app"
    session_secret: str = "change-me"
    cors_origins: str = "http://localhost:5173"


settings = Settings()
