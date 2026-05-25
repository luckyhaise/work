from sqlalchemy.orm import relationship , Mapped , mapped_column 
from sqlalchemy import   Boolean , String , DateTime ,Text,ARRAY , ForeignKey 
from sqlalchemy.dialects.postgresql import UUID as PG_UUID 
from uuid import uuid4, UUID
from typing import List, Optional
from database import Base
from datetime import datetime , UTC 



class DBuser(Base):
    __tablename__ = "users"
    user_id : Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True),primary_key=True, default=lambda:uuid4())
    user_name :Mapped[str] = mapped_column(String(20),unique=True,nullable=False)
    name :Mapped[str] = mapped_column(String(30),nullable=False)
    email:Mapped[str] = mapped_column(String(35),unique=True,nullable=False)
    password: Mapped[str] = mapped_column(Text,nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime,default=lambda:datetime.now(UTC)) 
    is_active: Mapped[bool] = mapped_column(Boolean,default=True)
    
    transcriptions: Mapped[List["Transcription"]] = relationship(
    back_populates="users"
)
class Transcription(Base):
    __tablename__ = "transcriptions"
    meeting_name:Mapped[str] = mapped_column(String(30),primary_key=True)
    user_id :Mapped[UUID] = mapped_column(ForeignKey("users.user_id"), nullable=False)
    summary : Mapped[str] = mapped_column(Text,nullable=False)
    action_items : Mapped[Optional[List[str]]] = mapped_column(ARRAY(String),nullable=True)
    users: Mapped["DBuser"] = relationship(back_populates="transcriptions")
    