from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Any, List

from .. import schemas, crud, models
from ..core import security
from ..db.database import get_db


router = APIRouter()


def get_current_user(
    token: str = Depends(security.oauth2_scheme), 
    db: Session = Depends(get_db)
) -> Any:
    """Get current user from JWT token."""
    token_data = security.verify_token(token.credentials)
    user_id = token_data.get("sub")
    
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = crud.get_user(db, user_id=int(user_id))
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or inactive",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


@router.get("/", response_model=List[schemas.TopicResponse])
async def read_topics(
    subject_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    """Get all topics for a specific subject."""
    # First check if the subject belongs to the current user
    subject = crud.get_subject(db, subject_id=subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject not found"
        )
    
    topics = crud.get_topics(db, subject_id=subject_id, skip=skip, limit=limit)
    return topics


@router.post("/", response_model=schemas.TopicResponse)
async def create_topic(
    topic: schemas.TopicCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Create a new topic."""
    # First check if the subject belongs to the current user
    subject = crud.get_subject(db, subject_id=topic.subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject not found"
        )
    
    db_topic = crud.create_topic(db, topic=topic)
    return db_topic


@router.get("/{topic_id}", response_model=schemas.TopicResponse)
async def read_topic(
    topic_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get a specific topic."""
    topic = crud.get_topic(db, topic_id=topic_id)
    if not topic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    # Check if the topic belongs to a subject that belongs to the current user
    subject = crud.get_subject(db, subject_id=topic.subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    return topic


@router.put("/{topic_id}", response_model=schemas.TopicResponse)
async def update_topic(
    topic_id: int,
    topic_update: schemas.TopicUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Update a specific topic."""
    topic = crud.get_topic(db, topic_id=topic_id)
    if not topic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    # Check if the topic belongs to a subject that belongs to the current user
    subject = crud.get_subject(db, subject_id=topic.subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    updated_topic = crud.update_topic(db, topic_id=topic_id, topic_update=topic_update)
    return updated_topic


@router.delete("/{topic_id}")
async def delete_topic(
    topic_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Delete a specific topic."""
    topic = crud.get_topic(db, topic_id=topic_id)
    if not topic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    # Check if the topic belongs to a subject that belongs to the current user
    subject = crud.get_subject(db, subject_id=topic.subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    crud.delete_topic(db, topic_id=topic_id)
    return {"message": "Topic deleted successfully"}