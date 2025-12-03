from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Any

from .. import schemas, crud
from ..core import security
from ..db.database import get_db
from ..core.config import settings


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


@router.get("/me", response_model=schemas.UserResponse)
async def read_users_me(current_user = Depends(get_current_user)) -> Any:
    """Get current user profile."""
    return current_user


@router.put("/me", response_model=schemas.UserResponse)
async def update_user_profile(
    user_update: schemas.UserUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> Any:
    """Update current user profile."""
    updated_user = crud.update_user(db, current_user.id, user_update)
    return updated_user