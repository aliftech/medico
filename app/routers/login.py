from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.controllers.login import userLogin
from core.config.database import get_db
from core.exception.user import UserInfoException
from app.schemas.login import UserLogin

signin = APIRouter()

class Signin:
    @signin.post("/login")
    def login(userlogin: UserLogin, session: Session = Depends(get_db)):
        try:
            userdata = userLogin(session, userlogin)
            return userdata
        except UserInfoException as err:
            raise HTTPException(**err.__dict__)