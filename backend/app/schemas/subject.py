from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class SubjectBase(BaseModel):
    name: str
    target_hours: Optional[float] = 0.0
    color: Optional[str] = "#3B82F6"


class SubjectCreate(SubjectBase):
    pass


class SubjectUpdate(BaseModel):
    name: Optional[str] = None
    target_hours: Optional[float] = None
    color: Optional[str] = None


class SubjectResponse(SubjectBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True