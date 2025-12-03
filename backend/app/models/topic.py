from sqlalchemy import Column, Integer, String, Float, Integer as SqlInt, DateTime, ForeignKey
from sqlalchemy.sql import func
from ..db.database import Base


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False, index=True)
    name = Column(String, nullable=False)
    estimated_hours = Column(Float, default=1.0)
    difficulty_level = Column(SqlInt, default=3)  # 1-5 scale
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())

    def __repr__(self):
        return f"<Topic(id={self.id}, name='{self.name}', subject_id={self.subject_id})>"