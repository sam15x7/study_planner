from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional


class ExamBase(BaseModel):
    name: str
    exam_date: date
    notes: Optional[str] = None


class ExamCreate(ExamBase):
    pass


class ExamUpdate(BaseModel):
    name: Optional[str] = None
    exam_date: Optional[date] = None
    notes: Optional[str] = None


class ExamResponse(ExamBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True