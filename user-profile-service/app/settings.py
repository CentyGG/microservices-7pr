from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "1234"
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()