from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Application configuration class.

    This class manages database connection details
    and other application-level configuration values.

    Pydantic automatically reads values from environment
    variables or the configured .env file.
    """
    primary_mongo_url: str
    external_mongo_url: str
    database_name: str = "infrastructure_db"
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
settings = Settings()