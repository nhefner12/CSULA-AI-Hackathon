from sqlalchemy import Column, Integer, String, Text, DateTime, Date, func
from .database import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    date = Column(Date, nullable=True)
    location = Column(String(255), nullable=True)
    host_org = Column(String(255), nullable=True)
    embedding = Column(Text, nullable=True)  # JSON array of floats
