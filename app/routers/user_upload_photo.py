from fastapi import APIRouter, Depends, File, UploadFile, Path
from sqlalchemy.orm import Session
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.user_upload_photo import upload_photos, get_profile_photo

photo = APIRouter()

class UserProfilePhoto:
    @photo.post("/profile-photo")
    def upload_photo(session: Session = Depends(get_db), token: str = Depends(JWTBearer()), file: UploadFile = File(...)):
        data = upload_photos(session, token, file)
        return data
    
    @photo.get("/profile-photo/{photo_id}")
    def get_photo(photo_id: int = Path(..., description="ID of photo profile to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_profile_photo(session, token, photo_id)
        return data