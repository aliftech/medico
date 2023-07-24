from fastapi import Body
from pydantic import BaseModel

class CreateBankMaster(BaseModel):
    bank_code: str = Body(...)
    bank_name: str = Body(...)
    bank_street: str = Body(...)
    phone: str = Body(...)
    fax: str = Body(...)
    website: str = Body(...)

class BankMaster(BaseModel):
    id_bank: int

    class Config:
        orm_mode = True

class BankMasterPagination(BaseModel):
    limit: int
    offset: int
    next_page: int
    next_page_url: str
    prev_page: int
    prev_page_url: str
    total_banks: int
    total_pages: int

    class Config:
        orm_mode = True