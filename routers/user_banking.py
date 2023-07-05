from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from schemas.user_bank_schema import CreateUserBank
from config.database import get_db
from auth.bearer import JWTBearer
from controllers.user_bank_controller import get_user_banking

bank = APIRouter()

class UserBanking:
    @bank.get("/user-bank")
    def get_user_banking(session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_user_banking(session, token)
        return data