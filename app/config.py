from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from typing import Dict
class Setting(BaseSettings):
    GEMINI_API_KEY : str
    GROQ_API_KEY: str
    POSTGRES_URL : str
    MAX_FILE_SIZE: int = 25 * 1024 * 1024
    model_config = ConfigDict(env_file = ".env",extra="ignore")
    groq_timeout : dict[str,int|None] = {"connect":10,"write":60,"read":60,"pool":None}
    # Max days it takes for a user to be called inactive
    MAX_DAYS_INACTIVE:int = 30
    ACCESS_TOKEN_PASS:str
    
settings = Setting()
