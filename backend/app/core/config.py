from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    database_url: str = Field(
        default="postgresql://app:app@localhost:5432/officeflow")
    secret_key: str = Field(default="dev-super-secret-change-me")
    access_token_expires_minutes: int = Field(default=60)
    jwt_algorithm: str = Field(default="HS256")
    cors_origins: str = Field(default="*")

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
