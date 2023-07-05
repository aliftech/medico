from datetime import datetime
from model.user_banks_model import UserBanksModel
from helper.response import ApiResponse
from auth.token import decodeJWT

def get_user_banking(session, token: str) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    user_id = decoded_token.get("user_id")

    bank = session.query(UserBanksModel).filter(UserBanksModel.user_id == user_id).first()

    if bank is not None:
        return ApiResponse(status_code=200, message="Success. ", data=bank)
    
    return ApiResponse(status_code=404, message="User bank not found. ")