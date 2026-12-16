from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "LivestockLogix"
    app_version: str = "2.0.0"
    database_url: str = "sqlite:///./livestocklogix.db"
    telemetry_temperature_min_c: float = -5.0
    telemetry_temperature_max_c: float = 10.0
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
settings = Settings()
