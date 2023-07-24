from sqlalchemy.orm import Session
from datetime import datetime
from app.schemas.refresh_token import UserToken
from app.model.refresh_token import RefreshToken
from core.helper.response import ApiResponse
from core.auth.refresh_token import generate_access_token

def get_access_token(session: Session, usertoken: UserToken)->ApiResponse:
    current_time = datetime.now()
    check_token = session.query(RefreshToken).filter(RefreshToken.token == usertoken.refresh_token and RefreshToken.expired_at < current_time).first()

    if check_token is not None:
        user_id = check_token.user_id
        token = generate_access_token(user_id)
        response = ApiResponse(
            status_code=200,
            message='Access token generated successfully.',
            data=token
        )
        return response

    response = ApiResponse(
        status_code=400,
        message='Invalid or expired refresh token.',
    )
    return response