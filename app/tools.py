from fastapi import UploadFile
from pathlib import Path
import aiofiles 
from uuid import uuid4
file_dir = Path(__file__).resolve().parents[1] / "storage"
# dir.mkdir(parents=True,exist_ok=True)
print(file_dir)
async def sav_upload(audio:UploadFile)->Path:
   fir_dir = file_dir / f"{uuid4()}_{audio.filename}"
   async with aiofiles.open(fir_dir,"wb") as f:
    while chunk := await audio.read(1024 *1024):
       await f.write(chunk)
    await audio.seek(0)  
    return fir_dir 