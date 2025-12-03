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


@router.get("/", response_model=List[schemas.AvailabilityResponse])
async def read_availability(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    """Get all availability slots for current user."""
    availability_slots = crud.get_availability(db, user_id=current_user.id, skip=skip, limit=limit)
    return availability_slots


@router.post("/", response_model=schemas.AvailabilityResponse)
async def create_availability(
    availability: schemas.AvailabilityCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Create a new availability slot."""
    db_availability = crud.create_availability(db, availability=availability, user_id=current_user.id)
    return db_availability


@router.get("/{availability_id}", response_model=schemas.AvailabilityResponse)
async def read_availability_by_id(
    availability_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get a specific availability slot."""
    availability = crud.get_availability_by_id(db, availability_id=availability_id)
    if not availability or availability.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Availability slot not found"
        )
    return availability


@router.put("/{availability_id}", response_model=schemas.AvailabilityResponse)
async def update_availability(
    availability_id: int,
    availability_update: schemas.AvailabilityUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Update a specific availability slot."""
    availability = crud.get_availability_by_id(db, availability_id=availability_id)
    if not availability or availability.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Availability slot not found"
        )
    updated_availability = crud.update_availability(db, availability_id=availability_id, availability_update=availability_update)
    return updated_availability


@router.delete("/{availability_id}")
async def delete_availability(
    availability_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Delete a specific availability slot."""
    availability = crud.get_availability_by_id(db, availability_id=availability_id)
    if not availability or availability.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Availability slot not found"
        )
    crud.delete_availability(db, availability_id=availability_id)
    return {"message": "Availability slot deleted successfully"}