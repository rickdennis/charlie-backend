from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "charlie-backend"
    debug: bool = False
    version: str = "0.1.0"
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    model_config = {"env_prefix": "APP_"}


settings = Settings()
