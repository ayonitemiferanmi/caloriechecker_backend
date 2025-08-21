from sqlalchemy import Column, Boolean, String, Integer, ForeignKey, DateTime, func
from sqlalchemy.dialects.mysql import VARCHAR
from sqlalchemy.orm import DeclarativeBase

from src.utils.utils import generate_uuid


class UserBase(DeclarativeBase):
    pass

class User(UserBase):
    __tablename__ = "users"

    id = Column(VARCHAR(512), primary_key=True, default=generate_uuid())
    name = Column(String(512), unique=True, index=True)
    username = Column(String(56), unique=True, index=True)
    email = Column(VARCHAR(512), unique=True, index=True)
    hashed_password = Column(String(512))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)
