from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    major = Column(String(255), nullable=True)
    year = Column(String(50), nullable=True)
    bio = Column(Text, nullable=True)
    goals = Column(Text, nullable=True)
    visibility_visible = Column(Integer, default=1)  # 1 = visible for matching
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    interests = relationship("UserInterest", back_populates="user", cascade="all, delete-orphan")
    embedding = relationship("UserEmbedding", back_populates="user", uselist=False, cascade="all, delete-orphan")


class UserInterest(Base):
    __tablename__ = "user_interests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    tag = Column(String(255), nullable=False)
    confidence_score = Column(Float, default=1.0)

    user = relationship("User", back_populates="interests")


class UserEmbedding(Base):
    __tablename__ = "user_embeddings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    profile_summary = Column(Text, nullable=True)
    # embedding stored as JSON array for portability; pgvector type in separate migration if needed
    embedding = Column(Text, nullable=True)  # JSON array of floats as string for SQLite compat; use Vector in PG

    user = relationship("User", back_populates="embedding")
