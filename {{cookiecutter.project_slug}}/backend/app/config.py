"""Application configuration."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Application
    app_name: str = "{{ cookiecutter.project_name }}"
    debug: bool = False

    # Server
    host: str = "0.0.0.0"
    port: int = {{ cookiecutter.backend_port }}

    # Database
    database_url: str = "sqlite+aiosqlite:///./data/app.db"

    # CORS
    cors_origins: list[str] = ["http://localhost:{{ cookiecutter.frontend_port }}"]


settings = Settings()
