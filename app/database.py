from sqlalchemy.orm import sessionmaker , DeclarativeBase
from sqlalchemy import   Engine, create_engine ,text
from sqlalchemy.ext.asyncio import create_async_engine , async_sessionmaker  , AsyncEngine


from config import settings

# import psycopg 

   
DB_URL =  settings.POSTGRES_URL

# Create a engine Object
engine = create_async_engine(url=DB_URL,echo=True)



Session_Local = async_sessionmaker(bind=engine,autoflush=False)
async def  get_db():
 db= Session_Local()
 try:
    yield db
 finally:
   await db.close()

class Base(DeclarativeBase):
    pass 

async def delete_table(engine:AsyncEngine,table_name):
     async with engine.begin() as conn:
       await  conn.execute(text(f"DROP TABLE IF EXISTS {table_name} CASCADE;"))
         