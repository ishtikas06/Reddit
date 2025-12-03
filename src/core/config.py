from pydantic_settings import BaseSettings
from typing import ClassVar

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str 
    ALGORITHM: str 
    ACCESS_TOKEN_EXPIRE_MINUTE: int  
    
    ISSUER: ClassVar[str] = "fastapi-auth-server"
    AUDIENCE: ClassVar[str] = "fastapi-clients"

    class Config:
        env_file = ".env"
        orm_model = True

settings = Settings()