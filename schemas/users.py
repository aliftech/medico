from datetime import date
from enum import Enum
from pydantic import BaseModel, Field
from typing import List

class UserStatus(str, Enum):
    active = "active"
    inactive = "inactive"

class UserSchema(BaseModel):
    name: str = Field(..., min_length=3, max_length=255)
    email: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=3, max_length=255)
    status: UserStatus = Field(default=UserStatus.active, min_length=3, max_length=50)
    created_at: date = Field(...)
    updated_at: date = Field(...)
    deleted_at: date = Field(...)

class Users(UserSchema):
    user_id: int

# list pegawai API
class User(BaseModel):
    limit: int = Field(default=5)
    offset: int = Field(default=0)
    data: List[Users]