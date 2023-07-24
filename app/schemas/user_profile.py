from fastapi import Form
from pydantic import BaseModel
from app.model.user_profiles import UserProfiles
from typing import List, Optional

class CreateUserProfile(BaseModel):
    address: str = Form(...)
    phone_number: str = Form(...)
    gender: str = Form(...)

class UserProfile(BaseModel):
    profile_id: int

    class Config:
        orm_mode = True

class UserProfilePagination(BaseModel):
    limit: int
    offset: int
    total_profiles: int

    class Config:
        orm_mode = True
