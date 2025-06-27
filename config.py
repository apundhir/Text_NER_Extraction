"""
Configuration settings for the Text NER Extraction API.
"""
import os
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # API Configuration
    api_title: str = "Text NER Extraction API"
    api_description: str = "A multilingual Named Entity Recognition API using Hugging Face models"
    api_version: str = "1.0.0"
    
    # Server Configuration
    host: str = Field(default="0.0.0.0", description="Server host")
    port: int = Field(default=8000, description="Server port")
    workers: int = Field(default=1, env="WORKERS")
    
    # Logging Configuration
    log_level: str = Field(default="INFO", description="Logging level")
    log_format: str = Field(
        default="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        description="Log format"
    )
    log_file: Optional[str] = Field(default="logs/api.log", env="LOG_FILE")
    log_max_size: int = Field(default=10, env="LOG_MAX_SIZE")  # MB
    log_backup_count: int = Field(default=5, env="LOG_BACKUP_COUNT")
    
    # Hugging Face Configuration
    model_name: str = Field(
        default="Babelscape/wikineural-multilingual-ner",
        description="Hugging Face model name"
    )
    api_token: Optional[str] = Field(
        default=None,
        description="Hugging Face API token"
    )
    
    # Model Configuration
    confidence_threshold: float = Field(
        default=0.5,
        description="Minimum confidence threshold for entity detection"
    )
    
    # Security Configuration
    cors_origins: list = Field(
        default=["*"],
        env="CORS_ORIGINS"
    )
    rate_limit_per_minute: int = Field(default=60, env="RATE_LIMIT_PER_MINUTE")
    
    # Performance Configuration
    max_batch_size: int = Field(default=10, env="MAX_BATCH_SIZE")
    request_timeout: int = Field(default=30, env="REQUEST_TIMEOUT")
    
    class Config:
        env_file = ".env"
        env_prefix = "APP_"
        case_sensitive = False


# Create settings instance
settings = Settings()

# Configure logger name
LOGGER_NAME = "text_ner_extraction" 