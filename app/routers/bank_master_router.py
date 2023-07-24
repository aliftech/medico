from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from app.schemas.bank_master_schema import CreateBankMaster
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.bank_master_controller import get_all_banks, get_bank_by_code, get_bank_by_id, create_new_bank, update_bank, delete_bank

router = APIRouter()

class BankMaster:
    @router.get("/banks/offset/{offset}")
    def all_banks(offset: int = Path(..., description="offset to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        limit = 10
        offset = offset
        data = get_all_banks(session, token, limit, offset)
        return data
    
    @router.get("/banks/id/{id_bank}")
    def get_bank_by_id(id_bank: int = Path(..., description="ID of the bank to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_bank_by_id(session, token, id_bank)
        return data
    
    @router.get("/banks/code/{bank_code}")
    def get_bank_by_code(bank_code: int = Path(..., description="Code of the bank to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_bank_by_code(session, token, bank_code)
        return data
    
    @router.post("/banks")
    def create_new_bank(bank: CreateBankMaster, session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = create_new_bank(session, token, bank)
        return data
    
    @router.put("/banks/{id_bank}")
    def update_bank(bank: CreateBankMaster, id_bank: int = Path(..., description="ID bank to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = update_bank(session, token, bank, id_bank)
        return data
    
    @router.delete("/banks/{id_bank}")
    def delete_bank(id_bank: int = Path(..., description="ID bank to retrieve"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = delete_bank(session, token, id_bank)
        return data