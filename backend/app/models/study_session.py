from sqlalchemy import Column, Integer, String, Date, Time, Integer as SqlInt, DateTime, Float, ForeignKey
from sqlalchemy.sql import func
from ..db.database import Base


class StudySession(Base):
    __tablename__ = "study_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False, index=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False, index=True)
    title = Column(String, nullable=True)
    scheduled_date = Column(Date, nullable=False)
    duration_hours = Column(Float, nullable=False)  # in hours
    status = Column(String, default="scheduled")  # scheduled, completed, skipped, in_progress
    actual_start_time = Column(Time, nullable=True)
    actual_end_time = Column(Time, nullable=True)
    actual_duration = Column(Float, nullable=True)  # in hours
    notes = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    def __repr__(self):
        return f"<StudySession(id={self.id}, user_id={self.user_id}, subject_id={self.subject_id}, topic_id={self.topic_id}, date={self.scheduled_date}, status='{self.status}')>"