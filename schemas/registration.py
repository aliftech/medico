from pydantic import BaseModel, EmailStr, root_validator
from model.user import UserStatus
from typing import List, Optional
from datetime import datetime
import bcrypt

class CreateRegistration(BaseModel):
    name: str
    email: EmailStr
    password: str
    status: UserStatus
    created_at: datetime
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None

    @root_validator(pre=True)
    def hash_password(cls, values):
        if 'password' in values:
            hashed_password = bcrypt.hashpw(values['password'].encode('utf-8'), bcrypt.gensalt())
            values['password'] = hashed_password.decode('utf-8')
        return values

class User(CreateRegistration):
    user_id: int
    class Config:
        orm_mode = True

class UserPagination(BaseModel):
    limit: int
    offset: int
    data: List[User]