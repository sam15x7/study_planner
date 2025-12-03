from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import schemas, crud, models
from ..core.security import get_current_user_from_token
from ..db.database import get_db
from ..services.scheduler import generate_study_schedule

router = APIRouter()


@router.post("/generate", response_model=List[schemas.StudySessionResponse])
async def generate_schedule(
    days_ahead: int = 30,
    current_user: dict = Depends(get_current_user_from_token),
    db: Session = Depends(get_db)
):
    """
    Generate a smart study schedule for the authenticated user.
    """
    try:
        sessions = generate_study_schedule(
            db=db, 
            user_id=current_user["user_id"], 
            days_ahead=days_ahead
        )
        
        # Create the study sessions in the database
        created_sessions = []
        for session in sessions:
            # Create the session in the database
            created_session = crud.create_study_session(
                db=db,
                study_session=session,
                user_id=current_user["user_id"]
            )
            # Convert to response schema
            response_session = schemas.StudySessionResponse.from_orm(created_session)
            created_sessions.append(response_session)
        
        return created_sessions
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error generating schedule: {str(e)}"
        )


@router.get("/", response_model=List[schemas.StudySessionResponse])
async def get_user_schedule(
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(get_current_user_from_token),
    db: Session = Depends(get_db)
):
    """
    Get the user's study schedule.
    """
    try:
        sessions = crud.get_study_sessions(
            db=db,
            user_id=current_user["user_id"],
            skip=skip,
            limit=limit
        )
        return sessions
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving schedule: {str(e)}"
        )