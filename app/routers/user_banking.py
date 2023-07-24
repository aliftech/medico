from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from app.schemas.user_bank_schema import CreateUserBank
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.user_bank_controller import get_user_banking, create_user_bank, update_user_bank

bank = APIRouter()

class UserBanking:
    @bank.get("/user-bank")
    def get_user_banking(session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_user_banking(session, token)
        return data
    
    @bank.post("/user-bank")
    def create_user_banking(bank: CreateUserBank, session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = create_user_bank(session, bank, token)
        return data
    
    @bank.put("/user-bank")
    def update_user_banking(bank: CreateUserBank, session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = update_user_bank(session, bank, token)
        return data