import json
from functools import lru_cache
from typing import Any

from dotenv import load_dotenv
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', case_sensitive=False, extra='ignore')

    APP_NAME: str = 'Document Manager Pro'
    DEBUG: bool = True
    SECRET_KEY: str = 'change-me'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120
    DATABASE_URL: str
    MONGODB_URL: str
    MONGODB_DB: str = 'document_manager'
    CORS_ORIGINS: list[str] = ['http://localhost:5176', 'http://127.0.0.1:5176']
    CORS_ORIGIN_REGEX: str | None = r'^https?://(localhost|127\.0\.0\.1)(:\d+)?$'
    CORS_ALLOW_CREDENTIALS: bool = True

    @staticmethod
    def _normalize_origin(value: str) -> str:
        return value.strip().strip('"').strip("'").rstrip('/')

    @field_validator('CORS_ORIGINS', mode='before')
    @classmethod
    def parse_cors_origins(cls, value: Any) -> list[str]:
        if value is None:
            return []

        if isinstance(value, str):
            cleaned_value = value.strip()
            if not cleaned_value:
                return []

            if cleaned_value.startswith('[') and cleaned_value.endswith(']'):
                try:
                    parsed = json.loads(cleaned_value)
                    if isinstance(parsed, list):
                        return [
                            normalized
                            for item in parsed
                            if isinstance(item, str)
                            for normalized in [cls._normalize_origin(item)]
                            if normalized
                        ]
                except json.JSONDecodeError:
                    pass

            return [
                normalized
                for item in cleaned_value.split(',')
                for normalized in [cls._normalize_origin(item)]
                if normalized
            ]

        if isinstance(value, list):
            return [
                normalized
                for item in value
                if isinstance(item, str)
                for normalized in [cls._normalize_origin(item)]
                if normalized
            ]

        return []

    @field_validator('CORS_ORIGIN_REGEX', mode='before')
    @classmethod
    def parse_cors_origin_regex(cls, value: Any) -> str | None:
        if value is None:
            return None
        if isinstance(value, str):
            cleaned_value = value.strip().strip('"').strip("'")
            return cleaned_value or None
        return str(value)


@lru_cache
def get_settings() -> Settings:
    return Settings()
