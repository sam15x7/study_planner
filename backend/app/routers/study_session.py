from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Any, List
from datetime import date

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


@router.get("/", response_model=List[schemas.StudySessionResponse])
async def read_study_sessions(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    """Get all study sessions for current user."""
    study_sessions = crud.get_study_sessions(db, user_id=current_user.id, skip=skip, limit=limit)
    return study_sessions


@router.post("/", response_model=schemas.StudySessionResponse)
async def create_study_session(
    study_session: schemas.StudySessionCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Create a new study session."""
    # Verify that the topic belongs to a subject that belongs to the current user
    topic = crud.get_topic(db, topic_id=study_session.topic_id)
    if not topic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    subject = crud.get_subject(db, subject_id=topic.subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Topic not found"
        )
    
    db_study_session = crud.create_study_session(db, study_session=study_session, user_id=current_user.id)
    return db_study_session


@router.get("/{session_id}", response_model=schemas.StudySessionResponse)
async def read_study_session(
    session_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get a specific study session."""
    study_session = crud.get_study_session(db, session_id=session_id)
    if not study_session or study_session.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Study session not found"
        )
    return study_session


@router.put("/{session_id}", response_model=schemas.StudySessionResponse)
async def update_study_session(
    session_id: int,
    session_update: schemas.StudySessionUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Update a specific study session."""
    study_session = crud.get_study_session(db, session_id=session_id)
    if not study_session or study_session.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Study session not found"
        )
    updated_session = crud.update_study_session(db, session_id=session_id, session_update=session_update)
    return updated_session


@router.delete("/{session_id}")
async def delete_study_session(
    session_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Delete a specific study session."""
    study_session = crud.get_study_session(db, session_id=session_id)
    if not study_session or study_session.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Study session not found"
        )
    crud.delete_study_session(db, session_id=session_id)
    return {"message": "Study session deleted successfully"}