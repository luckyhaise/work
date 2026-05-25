from fastapi import HTTPException ,Depends,status
from fastapi.responses import JSONResponse 
from hash_password import hash_password
from database import  get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from models import DBuser 
from schemas import UserCreate




async def add_user(User:UserCreate,db:AsyncSession= Depends(get_db)):
   try:
      new_user = DBuser(user_name=User.user_name.lower()
                        ,name= User.name.capitalize(),
                        password = hash_password(User.password),
                        email= User.email)
      db.add(new_user)
      await  db.commit()
      
      return(JSONResponse(content="User created Sucessfully",status_code=200))
   
   except IntegrityError :
      await db.rollback()
      raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Username or Email already registered")
   
   except Exception as e:
      await db.rollback()
      raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))