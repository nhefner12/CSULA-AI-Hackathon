from sqlalchemy import Column, Integer, String, Text, DateTime, func
from .database import Base


class Club(Base):
    __tablename__ = "clubs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(255), nullable=True)
    meeting_times = Column(String(255), nullable=True)
    contact_info = Column(String(255), nullable=True)
    embedding = Column(Text, nullable=True)  # JSON array of floats for vector similarity
