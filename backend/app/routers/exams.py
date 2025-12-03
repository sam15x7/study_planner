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


@router.get("/", response_model=List[schemas.ExamResponse])
async def read_exams(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    """Get all exams for current user."""
    exams = crud.get_exams(db, user_id=current_user.id, skip=skip, limit=limit)
    return exams


@router.post("/", response_model=schemas.ExamResponse)
async def create_exam(
    exam: schemas.ExamCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Create a new exam."""
    db_exam = crud.create_exam(db, exam=exam, user_id=current_user.id)
    return db_exam


@router.get("/{exam_id}", response_model=schemas.ExamResponse)
async def read_exam(
    exam_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get a specific exam."""
    exam = crud.get_exam(db, exam_id=exam_id)
    if not exam or exam.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    return exam


@router.put("/{exam_id}", response_model=schemas.ExamResponse)
async def update_exam(
    exam_id: int,
    exam_update: schemas.ExamUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Update a specific exam."""
    exam = crud.get_exam(db, exam_id=exam_id)
    if not exam or exam.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    updated_exam = crud.update_exam(db, exam_id=exam_id, exam_update=exam_update)
    return updated_exam


@router.delete("/{exam_id}")
async def delete_exam(
    exam_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Delete a specific exam."""
    exam = crud.get_exam(db, exam_id=exam_id)
    if not exam or exam.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    crud.delete_exam(db, exam_id=exam_id)
    return {"message": "Exam deleted successfully"}