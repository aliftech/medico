from fastapi import Body
from pydantic import BaseModel
from app.model.user_banks_model import UserBanksModel
from typing import List

class CreateUserBank(BaseModel):
    bank_code: int = Body(...)
    account_number: int = Body(...)
    account_name: str = Body(...)
    bank_street: str = Body(...) 

class UserBanks(CreateUserBank):
    bank_id: int
    class Config:
        orm_mode = True

class UserBankPagination(BaseModel):
    limit: int
    offset: int
    data: List[UserBanks]