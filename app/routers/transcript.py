from fastapi import File,UploadFile,HTTPException ,Depends,status ,Header 
from fastapi.responses import JSONResponse 
from services.transcribe import transcribe 
from services.ai_text import ai_text
from tools import sav_upload
from config import settings
from database import get_db
from models import Transcription
from schemas import analyze_transcript
import httpx 
from pydantic import ValidationError
from auth import read_tokens


def validate_token(auth:str=Header(...)):
    token_type, token = auth.split(" ")
    if token_type.lower != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token type. Bearer token accepted")
    data = read_tokens(token=token)
    user_id = data.get("user_id")
    if user_id is None:
       raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Token Payload")
    return user_id    
        
    


async def transcribed(audio:UploadFile= File(),db = Depends(get_db),user_id = Depends(validate_token)):
   
   # using the save_upload function to save the file and calculate its Size
   temp_path,size = await sav_upload(audio)
   # Setting the maximum size for uploads
   if size > settings.MAX_FILE_SIZE:
      
      raise HTTPException(status_code=413,detail="File size is over 25mb Limit")
   

   # Using the transcribe function to convert the audio file into text
   try:
      transcription = await transcribe(temp_path)
      
      formatted_output = await ai_text(transcription)
      # Using analzye_transcipt pydentic class to validate the data
      final_output = analyze_transcript.model_validate_json(formatted_output).model_dump()
      new_meeting = Transcription(meeting_name=audio.filename ,user_id=user_id,summary =final_output["summary"],action_items = final_output["action_items"]) 
      db.add(new_meeting)
      await db.commit()
   except httpx.TimeoutException:
      raise HTTPException(status_code=status.HTTP_504_GATEWAY_TIMEOUT,detail="Took too long. Timeout")
   except httpx.HTTPError:
      raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,detail="External AI service Unavaliable")
   except ValidationError:
      raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,detail="Model returned Invalid data")
   except Exception as e:
      print(e)
      raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail= "Undocumented internal error")
   finally:
    # Deleting the audio  
    
    
    if temp_path.exists():

       temp_path.unlink()


   return JSONResponse(status_code=status.HTTP_201_CREATED,content={"text":final_output["summary"],"size":size})