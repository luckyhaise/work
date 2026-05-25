from pydantic import BaseModel,Field,EmailStr
from typing import List,Optional
from uuid import UUID
from datetime import datetime,UTC


class analyze_transcript(BaseModel):
    summary: str = Field(...,description="The Summary of the entire meeting")
    action_items : List[str] = Field(default=[],description="A list of action items mentioned in the meeting")
analyze_transcript.model_validate_json

class UserLogin(BaseModel):
    user_name: str = Field(..., min_length=5, max_length=20, pattern="^[a-zA-Z0-9_]+$")
    password: str = Field(..., min_length=5, max_length=20, pattern="^[a-zA-Z0-9_]+$")

class UsersBase(UserLogin):
     
    
    name:str = Field(..., description="Name of the user")
    email:EmailStr =Field(Optional,description="Email of the User")
    
   
class UserCreate(UsersBase):
        password : str = Field(..., min_length=5,max_length=20,pattern="^[a-zA-Z0-9_]+$",description="description of the user")

class UserResponse(UsersBase):
    user_id :UUID
    created_at : datetime = Field(default_factory= lambda: datetime.now(UTC))
    is_active : bool

payload = {
    "name" :"Lucky Dubey" ,
    "email" :"dublucky2@gmail.com"

}
class Transcription(UserResponse):
    summary: str = Field(...,description="Summary of the Transcription")
    action_items : Optional[List[str]]= Field(default=[],description="Action Items if the recording")
    

