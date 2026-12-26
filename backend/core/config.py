from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL = str

    GITHUB_CLIENT_ID: str
    GITHUB_CLIENT_SECRET: str

    SECRET_KEY: str
    FRONTEND_URL: str

    class Config:
        env_file = ".env"

settings = Settings()