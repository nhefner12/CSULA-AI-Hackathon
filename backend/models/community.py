from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, func
from .database import Base


class Community(Base):
    __tablename__ = "communities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    topic = Column(String(255), nullable=True)
    created_by_agent_flag = Column(Integer, default=0)  # 1 if suggested by Community Builder
    created_at = Column(DateTime(timezone=True), server_default=func.now())
