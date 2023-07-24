from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.controllers.register import registration
from core.config.database import get_db
from core.exception.user import UserInfoException
from app.schemas.registration import CreateRegistration

register = APIRouter()

class Users:
    @register.post("/registration")
    def registration(userdata: CreateRegistration, session: Session = Depends(get_db)):
        try:
            userdata = registration(session, userdata)
            return userdata
        except UserInfoException as err:
            raise HTTPException(**err.__dict__)
