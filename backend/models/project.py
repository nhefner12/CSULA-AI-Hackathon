from sqlalchemy import Column, Integer, String, Text, ForeignKey
from .database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    required_skills = Column(Text, nullable=True)  # comma-separated or JSON
    owner_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    embedding = Column(Text, nullable=True)  # JSON array of floats
