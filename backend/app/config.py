"""Application configuration settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Centralized configuration values."""

    model_config = SettingsConfigDict(env_prefix="FX_")

    # Server
    PORT: int = 8000

    # Frankfurter API
    FRANKFURTER_BASE_URL: str = "https://api.frankfurter.dev"
    FRANKFURTER_TIMEOUT: float = 10.0

    # Retry configuration
    RETRY_ATTEMPTS: int = 3
    RETRY_WAIT_SECONDS: float = 1.0
    RETRY_MAX_WAIT_SECONDS: float = 10.0

    # Cache configuration
    CACHE_TTL_SECONDS: int = 60
    CACHE_MAX_SIZE: int = 100

    # Fallback data
    FALLBACK_DATA_PATH: str = "data/sample_fx.json"


settings = Settings()
