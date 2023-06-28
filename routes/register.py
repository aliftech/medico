from sqlalchemy.orm import Session
from exception.user import UserEmailUsed
from model.user import UserData
from schemas.registration import CreateRegistration

def registration(session: Session, userdata: CreateRegistration) -> UserData:
    user_detail = session.query(UserData).filter(UserData.email == userdata.email).first()
    if user_detail is not None:
        raise UserEmailUsed
    user = UserData(**userdata.dict())
    session.add(user)
    session.commit()
    session.refresh(user)
    return user