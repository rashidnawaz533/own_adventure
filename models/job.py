import string
from turtle import color
from xxlimited import Str
from sqlalchemy import Column, Integer, Nullable, String, DateTime, Boolean, ForeignKey, JSON, column, null, true
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from db.database import Base

class StoryJob(Base):
    __table__ = "story_jobs"
    
    id= Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, index=True, unique=True)
    session_id = Column(String, index=True)
    theme = Column(String)
    Status = Coloumn(String)
    Story_id = Column(Integer, nullable=True)
    error = Column(string, nullable=True)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    completed_job = column(DateTime(timezone=True),Nullable=True)