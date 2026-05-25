from jose import jwt
from config import settings
from datetime import datetime, timedelta , UTC
def create_tokens(data:dict):
    to_encode = data.copy()
    expire  = datetime.now(UTC) + timedelta(hours=24)
    to_encode.update({"exp":expire})
    token = jwt.encode(
        to_encode,
        settings.ACCESS_TOKEN_PASS,
        algorithm="HS256"
        
     )
    return token
uo = create_tokens({"user_id":"lucky_haihsdkodhf"})

print(uo)

def read_tokens(token:str):
   return jwt.decode(token=token,
               key=settings.ACCESS_TOKEN_PASS,
               algorithms="HS256"
               
               )

print( read_tokens(uo))