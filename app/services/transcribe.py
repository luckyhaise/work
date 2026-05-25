import httpx 
from pathlib import Path
# from dotenv import load_dotenv
from config import settings
import os

# load_dotenv()
GROQ_API_KEY = settings.GROQ_API_KEY

URL = "https://api.groq.com/openai/v1/audio/transcriptions"

timeout = httpx.Timeout(**settings.groq_timeout)
async def transcribe(file):
    if file == None :
        fil= Path(__file__).resolve().parents[2] / "storage" 
        try:
            file = next(p for p in fil.rglob("*") if p.is_file() and p.suffix.lower() not in [".txt",".json"])
        except:
            raise FileNotFoundError(f"Failed to Upload audio file in {fil}")
        print(file)
    data = {
        "model": "whisper-large-v3"  
    }
    header = {"Authorization": f"Bearer {GROQ_API_KEY}"}

    files = {"file": (file.name,file.read_bytes())}
    async with httpx.AsyncClient() as client:

    
     response = await client.post(timeout=httpx.Timeout(timeout=timeout),url=URL,files=files,data=data,headers= header )
        
     if response.status_code == 200:
                result = response.json()
                transcript_text = result.get("text")
                
     else:
                print(f"Your request failed status code {response.status_code}")
                print(f"Details: {response.text}")
    return transcript_text
