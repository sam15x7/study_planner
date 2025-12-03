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


@router.get("/", response_model=List[schemas.SubjectResponse])
async def read_subjects(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    """Get all subjects for current user."""
    subjects = crud.get_subjects(db, user_id=current_user.id, skip=skip, limit=limit)
    return subjects


@router.post("/", response_model=schemas.SubjectResponse)
async def create_subject(
    subject: schemas.SubjectCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Create a new subject."""
    db_subject = crud.create_subject(db, subject=subject, user_id=current_user.id)
    return db_subject


@router.get("/{subject_id}", response_model=schemas.SubjectResponse)
async def read_subject(
    subject_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get a specific subject."""
    subject = crud.get_subject(db, subject_id=subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject not found"
        )
    return subject


@router.put("/{subject_id}", response_model=schemas.SubjectResponse)
async def update_subject(
    subject_id: int,
    subject_update: schemas.SubjectUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Update a specific subject."""
    subject = crud.get_subject(db, subject_id=subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject not found"
        )
    updated_subject = crud.update_subject(db, subject_id=subject_id, subject_update=subject_update)
    return updated_subject


@router.delete("/{subject_id}", response_model=schemas.SubjectResponse)
async def delete_subject(
    subject_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Delete a specific subject."""
    subject = crud.get_subject(db, subject_id=subject_id)
    if not subject or subject.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subject not found"
        )
    deleted_subject = crud.delete_subject(db, subject_id=subject_id)
    return deleted_subject