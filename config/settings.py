"""Configuration management for test framework."""

from pydantic_settings import BaseSettings
from pydantic import Field
from functools import lru_cache
import os


class Settings(BaseSettings):
    """Application settings from environment variables."""
    
    # API Configuration
    api_base_url: str = Field(default="http://localhost:8000", alias="API_BASE_URL")
    api_timeout: int = Field(default=10, alias="API_TIMEOUT")
    api_retries: int = Field(default=3, alias="API_RETRIES")
    
    # Microservices Configuration
    microservice_1_url: str = Field(default="http://localhost:8001", alias="MICROSERVICE_1_URL")
    microservice_2_url: str = Field(default="http://localhost:8002", alias="MICROSERVICE_2_URL")
    microservice_timeout: int = Field(default=5, alias="MICROSERVICE_TIMEOUT")
    
    # AI Pipeline Configuration
    ai_pipeline_url: str = Field(default="http://localhost:8003", alias="AI_PIPELINE_URL")
    ai_api_key: str = Field(default="", alias="AI_API_KEY")
    ai_model_name: str = Field(default="gpt-3.5-turbo", alias="AI_MODEL_NAME")
    
    # Database Configuration
    db_host: str = Field(default="localhost", alias="DB_HOST")
    db_port: int = Field(default=5432, alias="DB_PORT")
    db_username: str = Field(default="postgres", alias="DB_USERNAME")
    db_password: str = Field(default="password", alias="DB_PASSWORD")
    db_name: str = Field(default="testdb", alias="DB_NAME")
    db_type: str = Field(default="postgresql", alias="DB_TYPE")
    
    # Redis Configuration
    redis_host: str = Field(default="localhost", alias="REDIS_HOST")
    redis_port: int = Field(default=6379, alias="REDIS_PORT")
    redis_password: str = Field(default="", alias="REDIS_PASSWORD")
    redis_db: int = Field(default=0, alias="REDIS_DB")
    
    # Logging Configuration
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    log_file: str = Field(default="./logs/test.log", alias="LOG_FILE")
    
    # Test Configuration
    test_environment: str = Field(default="local", alias="TEST_ENVIRONMENT")
    enable_allure_reports: bool = Field(default=True, alias="ENABLE_ALLURE_REPORTS")
    screenshots_dir: str = Field(default="./screenshots", alias="SCREENSHOTS_DIR")
    test_data_dir: str = Field(default="./test_data", alias="TEST_DATA_DIR")
    
    # CI/CD Configuration
    ci_environment: bool = Field(default=False, alias="CI_ENVIRONMENT")
    ci_build_id: str = Field(default="", alias="CI_BUILD_ID")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "allow"
    
    @property
    def db_connection_string(self) -> str:
        """Generate database connection string."""
        if self.db_type == "postgresql":
            return f"postgresql://{self.db_username}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        elif self.db_type == "mysql":
            return f"mysql+pymysql://{self.db_username}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        elif self.db_type == "mongodb":
            return f"mongodb://{self.db_username}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")
    
    @property
    def redis_connection_string(self) -> str:
        """Generate Redis connection string."""
        password_part = f":{self.redis_password}@" if self.redis_password else ""
        return f"redis://{password_part}{self.redis_host}:{self.redis_port}/{self.redis_db}"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
