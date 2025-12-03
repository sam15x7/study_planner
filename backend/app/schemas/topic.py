from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TopicBase(BaseModel):
    subject_id: int
    name: str
    estimated_hours: Optional[float] = 1.0
    difficulty_level: Optional[int] = 3  # 1-5 scale


class TopicCreate(TopicBase):
    pass


class TopicUpdate(BaseModel):
    name: Optional[str] = None
    estimated_hours: Optional[float] = None
    difficulty_level: Optional[int] = None


class TopicResponse(TopicBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True