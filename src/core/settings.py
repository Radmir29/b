import os
import dotenv
from pydantic_settings import BaseSettings

dotenv.load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL: str = os.environ.get(
        'DATABASE_URL', 'sqlite+aiosqlite:///./database.db'
    )
    DATABASE_ECHO: bool = False
    SECRET_KEY: str = os.environ.get(
        'SECRET_KEY', 'bulat+azat'
    )
    JWT_ALGORITHM: str = os.environ.get(
        'JWT_ALGORITHM', 'HS256'
    )

def get_settings():
    return Settings()
