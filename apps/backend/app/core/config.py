from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AKM Enterprise"
    database_url: str = "sqlite:///./data/akm_enterprise.db"
    secret_key: str = "dev-secret-change-me"
    access_token_expire_minutes: int = 480
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
