# from dotenv import load_dotenv 
import os 
from pathlib import Path
from httpx import AsyncClient
from config import settings
import asyncio
# load_dotenv()
API_KEY= settings.GEMINI_API_KEY

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent"

header= {
    "x-goog-api-key": API_KEY,
    "Content-Type": "application/json"
}
async def ai_text(text:str):
     
    prompt = f"""
Return ONLY valid JSON.

Format:
{{
  "summary": "...",
  "action_items": ["...", "..."]
}}

Transcript:
{text}
"""
    payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": prompt
                }
            ]
        }
    ]
}
    
    
    async with AsyncClient() as client:
        response = await client.post(url=URL,headers=header,json=payload)
        if response.status_code == 200:
            print(response.json())
        else:
            print(f"Your request failed status code {response.status_code}")
            print(f"Details: {response.text}")
        
    
