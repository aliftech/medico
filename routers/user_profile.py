from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from schemas.user_profile import CreateUserProfile
from config.database import get_db
from auth.bearer import JWTBearer
from controllers.user_profiles import create_user_profile, update_user_profile, get_all_user_profile, get_user_profile
from exception.user_profile import UserProfileInfoException

router = APIRouter()

class UserProfile:
    @router.get("/user-profile")
    def get_all_data(session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        try:
            limit = 10
            offset = 0
            data = get_all_user_profile(session, token, limit, offset)
            return data
        except UserProfileInfoException as err:
            raise HTTPException(**err.__dict__)
        
    @router.get("/user-profile/{profile_id}")
    def get_user_profile(profile_id: int = Path(..., description="ID of the user profile to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        try:
            data = get_user_profile(session, token, profile_id)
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