import asyncio
from database import delete_table
from database import engine, Base 
from models import *
async def d(): 
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__":
    asyncio.run(d())
