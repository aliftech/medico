from sqlalchemy.orm import Session
from datetime import datetime
from schemas.registration import CreateRegistration
from model.user import UserData
from helper.response import ApiResponse, create_api_exception

def registration(session: Session, userdata: CreateRegistration) -> UserData:
    user_detail = session.query(UserData).filter(UserData.email == userdata.email).first()
    if user_detail is not None:
        response = ApiResponse(status_code=400, message='Email is already used')
        raise create_api_exception(response)

    current_time = datetime.now()  # Get the current timestamp
    userdata.created_at = current_time  # Assign the current timestamp to the created_at

    user = UserData(**userdata.dict())
    session.add(user)
    session.commit()
    session.refresh(user)
    response = ApiResponse(status_code=200, message='Registration success.')
    return create_api_exception(response)
