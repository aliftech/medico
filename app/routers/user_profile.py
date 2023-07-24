from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from app.schemas.user_profile import CreateUserProfile
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.user_profiles import create_user_profile, update_user_profile, get_user_profile
from core.exception.user_profile import UserProfileInfoException

router = APIRouter()

class UserProfile:
    @router.get("/user-profile")
    def get_user_profile(session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        try:
            data = get_user_profile(session, token)
            return data
        except UserProfileInfoException as err:
            raise HTTPException(**err.__dict__)

    @router.post("/user-profile")
    def create_profile(profile: CreateUserProfile, session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        try:
            data = create_user_profile(session, profile, token)
            return data
        except UserProfileInfoException as err:
            raise HTTPException(**err.__dict__)

    @router.put("/user-profile")
    def update_profile(profile: CreateUserProfile, session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        try:
            data = update_user_profile(session, profile, token)
            return data
        except UserProfileInfoException as err:
            raise HTTPException(**err.__dict__)