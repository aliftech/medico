from fastapi import Form
from pydantic import BaseModel
from model.user_profiles import UserProfiles
from typing import List

class CreateUserProfile(BaseModel):
    address: str = Form(...)
    phone_number: str = Form(...)
    gender: str = Form(...)

class UserProfiles(CreateUserProfile):
    profile_id: int
    class Config:
        orm_mode =  True

class UserProfilePagination(BaseModel):
    limit: int
    offset: int
    data: List[UserProfiles]