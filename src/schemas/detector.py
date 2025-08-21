from pydantic import BaseModel, HttpUrl
from pydantic_ai import ImageUrl
from datetime import datetime
import json

class DetectorBase(BaseModel):
    image_url: ImageUrl

class DetectorResponse(DetectorBase):
    id: str
    user_id: str
    name: str
    username: str
    detection: json
    calorie_calculated: float
    visit_count: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes: True
