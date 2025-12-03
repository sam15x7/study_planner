from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

from . import models, schemas


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user: schemas.UserCreate):
    from .core.security import get_password_hash
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        username=user.username,
        full_name=user.full_name,
        hashed_password=hashed_password,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if user_update.full_name is not None:
        db_user.full_name = user_update.full_name
    if user_update.email is not None:
        db_user.email = user_update.email
    db.commit()
    db.refresh(db_user)
    return db_user


def get_subjects(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Subject).filter(models.Subject.user_id == user_id).offset(skip).limit(limit).all()


def get_subject(db: Session, subject_id: int):
    return db.query(models.Subject).filter(models.Subject.id == subject_id).first()


def create_subject(db: Session, subject: schemas.SubjectCreate, user_id: int):
    db_subject = models.Subject(**subject.dict(), user_id=user_id)
    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)
    return db_subject


def update_subject(db: Session, subject_id: int, subject_update: schemas.SubjectUpdate):
    db_subject = db.query(models.Subject).filter(models.Subject.id == subject_id).first()
    update_data = subject_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_subject, field, value)
    db.commit()
    db.refresh(db_subject)
    return db_subject


def delete_subject(db: Session, subject_id: int):
    db_subject = db.query(models.Subject).filter(models.Subject.id == subject_id).first()
    if db_subject:
        db.delete(db_subject)
        db.commit()
    return db_subject


def get_topics(db: Session, subject_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Topic).filter(models.Topic.subject_id == subject_id).offset(skip).limit(limit).all()


def get_topic(db: Session, topic_id: int):
    return db.query(models.Topic).filter(models.Topic.id == topic_id).first()


def create_topic(db: Session, topic: schemas.TopicCreate):
    db_topic = models.Topic(**topic.dict())
    db.add(db_topic)
    db.commit()
    db.refresh(db_topic)
    return db_topic


def update_topic(db: Session, topic_id: int, topic_update: schemas.TopicUpdate):
    db_topic = db.query(models.Topic).filter(models.Topic.id == topic_id).first()
    update_data = topic_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_topic, field, value)
    db.commit()
    db.refresh(db_topic)
    return db_topic


def delete_topic(db: Session, topic_id: int):
    db_topic = db.query(models.Topic).filter(models.Topic.id == topic_id).first()
    if db_topic:
        db.delete(db_topic)
        db.commit()
    return db_topic


def get_exams(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Exam).filter(models.Exam.user_id == user_id).offset(skip).limit(limit).all()


def get_exam(db: Session, exam_id: int):
    return db.query(models.Exam).filter(models.Exam.id == exam_id).first()


def create_exam(db: Session, exam: schemas.ExamCreate, user_id: int):
    db_exam = models.Exam(**exam.dict(), user_id=user_id)
    db.add(db_exam)
    db.commit()
    db.refresh(db_exam)
    return db_exam


def update_exam(db: Session, exam_id: int, exam_update: schemas.ExamUpdate):
    db_exam = db.query(models.Exam).filter(models.Exam.id == exam_id).first()
    update_data = exam_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_exam, field, value)
    db.commit()
    db.refresh(db_exam)
    return db_exam


def delete_exam(db: Session, exam_id: int):
    db_exam = db.query(models.Exam).filter(models.Exam.id == exam_id).first()
    if db_exam:
        db.delete(db_exam)
        db.commit()
    return db_exam


def get_availability(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Availability).filter(models.Availability.user_id == user_id).offset(skip).limit(limit).all()


def get_availability_by_id(db: Session, availability_id: int):
    return db.query(models.Availability).filter(models.Availability.id == availability_id).first()


def create_availability(db: Session, availability: schemas.AvailabilityCreate, user_id: int):
    db_availability = models.Availability(**availability.dict(), user_id=user_id)
    db.add(db_availability)
    db.commit()
    db.refresh(db_availability)
    return db_availability


def update_availability(db: Session, availability_id: int, availability_update: schemas.AvailabilityUpdate):
    db_availability = db.query(models.Availability).filter(models.Availability.id == availability_id).first()
    update_data = availability_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_availability, field, value)
    db.commit()
    db.refresh(db_availability)
    return db_availability


def delete_availability(db: Session, availability_id: int):
    db_availability = db.query(models.Availability).filter(models.Availability.id == availability_id).first()
    if db_availability:
        db.delete(db_availability)
        db.commit()
    return db_availability


def get_study_sessions(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.StudySession).filter(models.StudySession.user_id == user_id).offset(skip).limit(limit).all()


def get_study_sessions_by_date(db: Session, user_id: int, date: date):
    return db.query(models.StudySession).filter(
        models.StudySession.user_id == user_id,
        models.StudySession.scheduled_date == date
    ).all()


def get_study_session(db: Session, session_id: int):
    return db.query(models.StudySession).filter(models.StudySession.id == session_id).first()


def create_study_session(db: Session, study_session: schemas.StudySessionCreate, user_id: int):
    db_session = models.StudySession(
        subject_id=study_session.subject_id,
        topic_id=study_session.topic_id,
        title=study_session.title,
        scheduled_date=study_session.scheduled_date,
        duration_hours=study_session.duration_hours,
        status=study_session.status,
        user_id=user_id
    )
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session


def update_study_session(db: Session, session_id: int, session_update: schemas.StudySessionUpdate):
    db_session = db.query(models.StudySession).filter(models.StudySession.id == session_id).first()
    update_data = session_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_session, field, value)
    db.commit()
    db.refresh(db_session)
    return db_session


def delete_study_session(db: Session, session_id: int):
    db_session = db.query(models.StudySession).filter(models.StudySession.id == session_id).first()
    if db_session:
        db.delete(db_session)
        db.commit()
    return db_session