from datetime import datetime
from app.model.user_profile_photos import UserProfilePhotoModel
from core.helper.response import ApiResponse
from core.auth.token import decodeJWT
import shutil
import random
import string
import os
from decouple import config
import posixpath

def upload_photos(session, token: str, file) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token. ")
    
    user_id = decoded_token.get("user_id")
    photo_name = create_random_name(20)
    file_path = os.path.join("uploads", "image", "photo", photo_name + ".png")
    current_time = datetime.now()

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    base_url = config("base_url")  # Replace with your actual base URL
    photo_url = base_url + posixpath.join("uploads", "image", "photo", photo_name + ".png")

    user_profile_photo = session.query(UserProfilePhotoModel).filter(UserProfilePhotoModel.user_id == user_id).first()
    if user_profile_photo is not None:
        user_profile_photo.user_id = user_id
        user_profile_photo.photo = photo_url
        user_profile_photo.updated_at = current_time
        session.commit()
    else:
        new_photo = UserProfilePhotoModel(
            user_id = user_id,
            photo = photo_url,
            created_at = current_time
        )
        session.add(new_photo)
        session.commit()
    
    return ApiResponse(status_code=200, message="Photo have been uploade. ", data=photo_url)

def create_random_name(length):
    letters = string.ascii_letters
    random_string = ''.join(random.choice(letters) for _ in range(length))
    return random_string

def get_profile_photo(session, token: str, photo_id: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    profile_photo = session.query(UserProfilePhotoModel).filter(UserProfilePhotoModel.photo_id == photo_id).first()

    if profile_photo is not None:
        return ApiResponse(status_code=200, message="Success", data=profile_photo)
    
    return ApiResponse(status_code=404, message="Profile photo not found. ")