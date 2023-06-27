from datetime import date
from pydantic import BaseModel, Field
from typing import List

class UserSchema(BaseModel):
    name: str = Field(..., min_length=3, max_length=255)
    email: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=3, max_length=255)
    status: str = Field(..., min_length=3, max_length=50)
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