from pydantic import BaseModel
from datetime import datetime, date, time
from typing import Optional


class StudySessionBase(BaseModel):
    subject_id: int
    topic_id: int
    title: Optional[str] = None
    scheduled_date: date
    duration_hours: float
    status: Optional[str] = "scheduled"  # scheduled, completed, skipped, in_progress


class StudySessionCreate(StudySessionBase):
    pass


class StudySessionUpdate(BaseModel):
    scheduled_date: Optional[date] = None
    scheduled_start_time: Optional[time] = None
    scheduled_duration: Optional[int] = None
    status: Optional[str] = None
    actual_start_time: Optional[time] = None
    actual_end_time: Optional[time] = None
    actual_duration: Optional[int] = None
    notes: Optional[str] = None


class StudySessionResponse(StudySessionBase):
    id: int
    user_id: int
    actual_start_time: Optional[time] = None
    actual_end_time: Optional[time] = None
    actual_duration: Optional[int] = None
    notes: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True