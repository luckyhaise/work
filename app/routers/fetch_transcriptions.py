from fastapi import FastAPI ,File,UploadFile,HTTPException ,Depends,status , Header
from fastapi.responses import JSONResponse 
from hash_password import hash_password,match_pass
from services.transcribe import transcribe 
from services.ai_text import ai_text
from tools import sav_upload
from config import settings
from database import Session_Local , Base , engine ,delete_table ,get_db
from sqlalchemy import text , select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from models import DBuser , Transcription
from schemas import analyze_transcript,UserCreate,UserLogin,UserResponse,UsersBase
import httpx 
from sqlalchemy.ext.asyncio import AsyncSession
from transcript import validate_token
from routers import add_user,login,transcript

async def fetch(user_id=Depends(validate_token),db:AsyncSession=Depends(get_db)):
 try:
   result = await db.execute(select(Transcription).where(Transcription.user_id == user_id))
   transcriptions = result.scalars().all(

   )
   formatted_list = []
   for item in transcriptions:
       formatted_list.append({
           "meeting_name":item.meeting_name,
           "summary": item.summary,
           "action_items": item.action_items,
           
           
       })
   return formatted_list
   
 except HTTPException :
     raise 
 except Exception as e:
     raise HTTPException("Internal Error occured ",status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
   
