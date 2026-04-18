from sqlalchemy import Column, Integer, String, Float, Text, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    resume_text = Column(Text)
    ats_score = Column(Float, default=0.0)
    stage = Column(String, default="ATS")  # ATS, Technical, HR, Scheduled, Rejected
    
    # Long-term memory for interviews
    technical_interview_data = Column(JSON, default=list) # List of {"q": ..., "a": ..., "score": ...}
    screening_data = Column(JSON, default=dict)
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
