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
from routers import add_user,login,transcript ,fetch_transcriptions

from auth import *
# import asyncio

app = FastAPI()



def validate_token(authorization:str=Header(...,alias="Authorization")):
    token_type, token = authorization.split(" ")
    if token_type.lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token type. Bearer token accepted")
    data = read_tokens(token=token)
    user_id = data.get("user_id")
    if user_id is None:
       raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Token Payload")
    return user_id
 
@app.post("/fetch")
async def fetch_parent(user_id=Depends(validate_token),db:AsyncSession=Depends(get_db)):
   return await fetch_transcriptions.fetch(user_id=user_id,db=db)
        
@app.post("/transcribe")
async def transcribed_parent(audio:UploadFile= File(),db = Depends(get_db),user_id:str = Depends(validate_token)):
    
  return await transcript.transcribed(audio=audio,db=db,user_id=user_id)

@app.post("/add_user")
async def add_user_parent(User:UserCreate,db:AsyncSession= Depends(get_db)):
   return await add_user.add_user(User=User,db=db)
      
@app.post("/get_data")
async def login_parent(User:UserLogin,db:AsyncSession=Depends(get_db)):
   return await login.login(User=User,db=db)