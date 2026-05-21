from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Setting(BaseSettings):
    GEMINI_API_KEY : str
    GROQ_API_KEY: str
    MAX_FILE_SIZE: int = 25 * 1024 * 1024
    model_config = ConfigDict(env_file = ".env",extra="ignore")
    
settings = Setting()
