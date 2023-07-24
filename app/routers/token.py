from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.config.database import get_db
from core.exception.token import TokenInfoException
from app.controllers.token import get_access_token
from app.schemas.refresh_token import UserToken

token = APIRouter()

class RefreshToken:
    @token.post("/token")
    def generate_token(usertoken: UserToken, session: Session = Depends(get_db)):
        try:
            userdata = get_access_token(session, usertoken)
            return userdata
        except TokenInfoException as err:
            raise HTTPException(**err.__dict__)