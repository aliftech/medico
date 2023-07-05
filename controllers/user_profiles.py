from sqlalchemy.orm import joinedload
from datetime import datetime
from model.user_profiles import UserProfiles
from model.user import UserData
from helper.response import ApiResponse
from auth.token import decodeJWT
from schemas.user_profile import UserProfilePagination

def get_all_user_profile(session, token: str, limit: int, offset: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    query = session.query(UserProfiles).options(joinedload(UserProfiles.user_data))
    total_profiles = query.count()
    user_profiles = query.offset(offset).limit(limit).all()

    if user_profiles is not None:
        # Remove the password field from user_data
        for profile in user_profiles:
            if profile.user_data:
                profile.user_data.password = "*****"
        
        pagination = UserProfilePagination(limit=limit, offset=offset, total_profiles=total_profiles)
        return ApiResponse(status_code=200, message="Success", data=user_profiles, pagination=pagination)
    
    return ApiResponse(status_code=404, message="Data not found. ")

def get_user_profile(session, token: str, profile_id: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    user_profile = session.query(UserProfiles).filter(UserProfiles.profile_id == profile_id).options(joinedload(UserProfiles.user_data)).first()

    if user_profile is not None:
        user_profile.user_data.password = '******'
        return ApiResponse(status_code=200, message="Success", data=user_profile)
    
    return ApiResponse(status_code=404, message="User profile not found. ")
    

def create_user_profile(session, profile, token: str) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")

    user_id = decoded_token.get("user_id")
    if not user_id:
        return ApiResponse(status_code=400, message="Invalid token payload.")

    user_profile = session.query(UserProfiles).filter(UserProfiles.user_id == user_id).first()
    if user_profile is not None:
        return update_user_profile(session, profile, token)  # Call the update_user_profile function

    current_time = datetime.now()
    new_user_profile = UserProfiles(
        user_id=user_id,
        address=profile.address,
        phone_number=profile.phone_number,
        gender=profile.gender,
        created_at=current_time
    )

    session.add(new_user_profile)
    session.commit()

    return ApiResponse(status_code=200, message="User profile created successfully.")

def update_user_profile(session, profile, token: str) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")

    user_id = decoded_token.get("user_id")
    if not user_id:
        return ApiResponse(status_code=400, message="Invalid token payload.")

    user_profile = session.query(UserProfiles).filter(UserProfiles.user_id == user_id).first()
    if user_profile is not None:
        current_time = datetime.now()
        user_profile.address = profile.address
        user_profile.phone_number = profile.phone_number
        user_profile.gender = profile.gender
        user_profile.updated_at = current_time
        session.commit()
        session.refresh(user_profile)
    else:
        return create_user_profile(session, profile, token)  # Call the create_user_profile function

    return ApiResponse(status_code=200, message="User profile updated successfully.")
