"""Environment-driven application configuration with zero hardcoded machine paths."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Twelve-factor configuration loaded from environment variables or .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="AgriCore Enterprise Platform", alias="AGRI_APP_NAME")
    env: str = Field(default="development", alias="AGRI_ENV")
    host: str = Field(default="0.0.0.0", alias="HOST")
    port: int = Field(default=8000, alias="PORT")
    database_url: str = Field(default="sqlite:///./data/agricore.db", alias="DATABASE_URL")
    upload_dir: Path = Field(default=Path("data/uploads"), alias="UPLOAD_DIR")
    secret_key: str = Field(default="dev-change-in-production-secret-key", alias="SECRET_KEY")
    cors_origins: str = Field(default="*", alias="CORS_ORIGINS")
    seed_demo_data: bool = Field(default=True, alias="SEED_DEMO_DATA")

    @property
    def cors_origin_list(self) -> list[str]:
        """Parse comma-separated CORS origins."""
        raw = self.cors_origins.strip()
        if not raw or raw == "*":
            return ["*"]
        return [origin.strip() for origin in raw.split(",") if origin.strip()]

    def ensure_runtime_directories(self) -> None:
        """Create relative runtime directories for uploads and SQLite storage if needed."""
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        if self.database_url.startswith("sqlite:///"):
            db_path_str = self.database_url.removeprefix("sqlite:///")
            if db_path_str and db_path_str != ":memory:":
                db_path = Path(db_path_str)
                if db_path.parent:
                    db_path.parent.mkdir(parents=True, exist_ok=True)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()
