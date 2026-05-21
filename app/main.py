from fastapi import FastAPI ,File,UploadFile,Header,HTTPException,Depends
from fastapi.responses import JSONResponse
from services.transcribe import transcribe
from tools import sav_upload

# def validate_audio(content_length:int = Header()):
#     MAX_FILE_SIZE = 25 * 1024 *1024
#     if content_length > MAX_FILE_SIZE:
#         raise HTTPException(status_code=413, detail="File size should be within 25mb")
#     return content_length


app = FastAPI()

@app.post("/input")
async def transcrib(audio:UploadFile= File()):
    
   temp_path = await sav_upload(audio)
    
    
   transcribed = await transcribe(temp_path)
   return JSONResponse(status_code=201,content={"text":transcribed})
     