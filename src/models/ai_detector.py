from sqlalchemy import Column, Boolean, String, Integer, ForeignKey, DateTime, FLOAT
from sqlalchemy.dialects.mysql import VARCHAR
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.sql import func
from src.utils.utils import generate_uuid
from src.models.user import User

class DetectorBase(DeclarativeBase):
    pass

class Detector(DetectorBase):
    __tablename__ = "detector_table"

    id = Column(VARCHAR(512), primary_key=True, default=generate_uuid())
    user_id = Column(VARCHAR(512), ForeignKey(User.id))
    name = Column(String(512), ForeignKey(User.name))
    username = Column(String(56), ForeignKey(User.username))
    detection = Column(String(512), unique=True, index=True)
    calorie_calculated = Column(FLOAT(25), unique=True, index=True)
    visit_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())
    image_url = Column(String(512))
