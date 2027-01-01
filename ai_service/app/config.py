import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    ai_service_require_django: bool = False
    django_internal_url: str = ""
    internal_service_issuer: str = "korastay-django"
    internal_service_audience: str = "korastay-ai"
    internal_service_token_secret: str = ""
    internal_service_keys: str = "{}"
    gemini_api_key: str = ""
    gemini_default_model: str = "gemini-2.0-flash"
    groq_api_key: str = ""
    groq_default_model: str = "llama-3.3-70b-versatile"
    provider_timeout_seconds: float = 15.0
    provider_retry_limit: int = 2

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
