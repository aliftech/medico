from fastapi import Body
from pydantic import BaseModel
from typing import List


class CreateMeatStorage(BaseModel):
    process_type: str = Body(...)
    meat_type: str = Body(...)
    animal_type: str = Body(...)
    temperature: str = Body(...)
    storage_time: str = Body(...)


class MeatStorage(CreateMeatStorage):
    guide_id: int

    class Config:
        orm_mode = True


class UserBankPagination(BaseModel):
    limit: int
    offset: int
    data: List[MeatStorage]
