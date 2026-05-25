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
Return ONLY a valid JSON object. Do not include any conversational text or markdown formatting (like ```json).

If no action items are found, set the "action_items" array to an empty list [].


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
            summerized_text = response.json()["candidates"][0]["content"]["parts"][0]["text"]
        else:
            print(f"Your request failed status code {response.status_code}")
            print(f"Details: {response.text}")
        
    return summerized_text