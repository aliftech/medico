from datetime import datetime
from app.model.user_banks_model import UserBanksModel
from core.helper.response import ApiResponse
from core.auth.token import decodeJWT

def get_user_banking(session, token: str) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    user_id = decoded_token.get("user_id")

    bank = session.query(UserBanksModel).filter(UserBanksModel.user_id == user_id).first()

    if bank is not None:
        return ApiResponse(status_code=200, message="Success. ", data=bank)
    
    return ApiResponse(status_code=404, message="User bank not found. ")

def create_user_bank(session, bank, token: str) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    user_id = decoded_token.get("user_id")
    if not user_id:
        return ApiResponse(status_code=400, message="Invalid token payload.")
    
    user_banking = session.query(UserBanksModel).filter(UserBanksModel.user_id == user_id).first()
    if user_banking is not None:
        return update_user_bank(session, bank, token)
    
    current_time = datetime.now()
    new_user_bank = UserBanksModel(
        user_id=user_id,
        bank_code=bank.bank_code,
        account_number=bank.account_number,
        account_name=bank.account_name,
        bank_street=bank.bank_street,
        created_at=current_time
    )

    session.add(new_user_bank)
    session.commit()

    return ApiResponse(status_code=200, message="User bank created successfully.")

def update_user_bank(session, bank, token: str) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    user_id = decoded_token.get("user_id")
    if not user_id:
        return ApiResponse(status_code=400, message="Invalid token payload.")
    
    user_bank = session.query(UserBanksModel).filter(UserBanksModel.user_id == user_id).first()
    if user_bank is not None:
        current_time = datetime.now()
        user_bank.bank_code = bank.bank_code,
        user_bank.account_number = bank.account_number,
        user_bank.account_name = bank.account_name,
        user_bank.bank_street = bank.bank_street,
        user_bank.updated_at = current_time
        session.commit()
        session.refresh(user_bank)
    else:
        return create_user_bank(session, bank, token)
    
    return ApiResponse(status_code=200, message="User banking updated successfully.")