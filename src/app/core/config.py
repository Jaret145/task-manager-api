from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(  # type: ignore[assignment]
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )

    # Flask
    flask_env: str = "development"
    flask_debug: bool = True
    flask_secret_key: str = "dev-secret"
    api_prefix: str = "/api/v1"

    # Database
    database_url: str = "postgresql+psycopg2://app_user:app_password@db:5432/app_db"

    # Redis
    redis_url: str = "redis://redis:6379/0"

    # JWT
    jwt_secret_key: str = "jwt-secret"
    jwt_access_token_expires: int = 3600

    # App
    log_level: str = "DEBUG"
    cache_default_timeout: int = 300


settings = Settings()
