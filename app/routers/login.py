from fastapi import  File,HTTPException ,Depends,status
from hash_password import match_pass
from database import get_db
from sqlalchemy import text , select
from sqlalchemy.ext.asyncio import AsyncSession
from models import DBuser 
from schemas import UserLogin
from auth import create_tokens


async def login(User:UserLogin,db:AsyncSession=Depends(get_db)):
   try:
      result = await db.execute(
         select(DBuser).where(DBuser.user_name == User.user_name.lower())
      )
      db_user = result.scalars().first()
      if not db_user: 
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Username not Found")
      if not match_pass(User.password,db_user.password) :
          raise HTTPException(detail="Incorrect Password",status_code=status.HTTP_401_UNAUTHORIZED)
      token =  create_tokens({"user_id":str(db_user.user_id)})

      return {
         "token" : token,
         "token_type" : "bearer",
         "user" : {
            "name": db_user.name,
            "email": db_user.email
            
         }
         
      }
   except HTTPException:
      raise
   except Exception as e:
      raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))
