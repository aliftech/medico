from sqlalchemy.orm import Session
from datetime import datetime
from app.schemas.registration import CreateRegistration
from app.model.user import UserData
from core.helper.response import ApiResponse

def registration(session: Session, userdata: CreateRegistration) -> ApiResponse:
    user_detail = session.query(UserData).filter(UserData.email == userdata.email).first()
    if user_detail is not None:
        response = ApiResponse(status_code=400, message='Email is already used')
        return response

    current_time = datetime.now()
    user = UserData(name=userdata.name, email=userdata.email, password=userdata.password, status=userdata.status, created_at=current_time)
    session.add(user)
    session.commit()
    session.refresh(user)

    response = ApiResponse(status_code=200, message='Registration success.')
    return response
