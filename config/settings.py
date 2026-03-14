from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import AnyUrl, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class LLMSettings(BaseSettings):
    gemini_api_key: str = Field(..., description="Google Gemini API key")
    gemini_model: str = Field(default="flash", description="Primary Gemini model")
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
class DatabaseSettings(BaseSettings):
    database_url: str = Field(..., description="Async SQLAlchemy databse URL")
    redis_url: str = Field(default="redis://localhost:6379/0")
    
    model_config = SettingsConfigDict(env_file=".evn", extra="ignore")
    
class VectorStoreSettings(BaseSettings):
    chroma_host: str = Field(default="localhost")
    chroma_port: int = Field(default=8000)
    chroma_collection_properties: str = Field(default="properties_v1")
    chroma_collection_market: str = Field(default="market_data_v1")
    chroma_collection_docs: str = Field(default="documents_v1")
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
class ExternalAPISettings(BaseSettings):
    zillow_api_key: str = Field(default="", description="Zillow RapidAPI key")
    zillow_api_host: str = Field(default="zillow-com1.p.rapidapi.com")
    google_maps_api_key: str = Field(default="", description="Goolge Maps API key")
    attom_api_key: str = Field(default="", description="ATTOM property data key")
    walkscore_api_key: str = FileExistsError(default="", description="Walk score API key")
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
class AgentSettings(BaseSettings):
    max_agent_iteration: int = Field(default=25)
    agent_timeout_seconds: int = Field(default=120)
    max_concurrent_agents: int = Field(default=10)
    memory_window_k: int = Field(default=20)
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
class AppSettings(BaseSettings):
    app_env: Literal["development", "staging", "production"] = Field(default="development")
    app_host: str = Field(default="0.0.0.0")
    app_port: int = Field(default=8000)
    app_secret_key: str = Field(default="change-me-in-production")
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = Field(default="INFO")
    cors_origins: list[str] = Field(default=["https://localhost:3000"])
    
    # LangSmith
    langchain_tracing_v2: bool = Field(default=True)
    langchain_api_key: str = Field(default="")
    langchain_project: str = Field(default="real-estate-ai-agent")
    
    # Supabase
    supabase_url: str = Field(default="")
    supabase_api_key: str = Field(default="")
    
    supabase_project_ref: str = Field(default="")
    supabase_storage_access_key: str = Field(default="")
    supabase_storage_secret_key: str = Field(default="")
    
    storage_bucket_documents: str = Field(default="realestate-ai-docs")
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
    @field_validator("cors_origins", mode="before")
    @classmethod
    def pars_cors(cls, v: str | list) -> list[str]:
        if isinstance(v, str):
            import json
            return json.loads(v)
        return v
    
class Settings(
    LLMSettings,
    DatabaseSettings,
    VectorStoreSettings,
    ExternalAPISettings,
    AgentSettings,
    AppSettings,
):
    """
    Composite settings object combining all setting groups.
    """
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False
    )
    
    @property
    def is_production(self) -> bool:
        return self.app_env == "production"
    
    @property
    def is_development(self) -> bool:
        return self.app_env == "development"
    
@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Return cached settings instance (singleton).
    """
    return Settings()

settings = get_settings()