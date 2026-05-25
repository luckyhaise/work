from fastapi import UploadFile
from pathlib import Path
import aiofiles 
from uuid import uuid4
file_dir = Path(__file__).resolve().parents[1] / "storage"

# This file saves the upload file and also calculates its length
async def sav_upload(audio:UploadFile)->Path:
   
   total_bytes = 0

   fir_dir = file_dir / f"{uuid4()}_{audio.filename}"
   async with aiofiles.open(fir_dir,"wb") as f:
    while chunk := await audio.read(1024 *1024):
       await f.write(chunk)
       total_bytes += len(chunk)
       
    mb = total_bytes / (1024*1024)


    await audio.seek(0)  
    return fir_dir ,mb
 