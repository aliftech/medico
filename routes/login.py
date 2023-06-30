from sqlalchemy.orm import Session
from schemas.login import UserLogin
from model.user import UserData
from helper.response import ApiResponse, create_api_exception
from auth.token import signJWT

def userLogin(session: Session, userlogin: UserLogin) -> UserData:
    user_detail = session.query(UserData).filter(UserData.email == userlogin.email and UserData.password == userlogin.password).first()

    if(user_detail is not None):
        token = signJWT(userlogin.email)
        response = ApiResponse(status_code=200, message='Login success. ', data=token)
        return create_api_exception(response)
    
    response = ApiResponse(status_code=404, message='Your email or password is not matches')
    return create_api_exception(response)