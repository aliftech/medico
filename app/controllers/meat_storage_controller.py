from datetime import datetime
from app.model.meat_storage_model import MeatStorage
from core.helper.response import ApiResponse
from core.auth.token import decodeJWT


def get_all_meat_storage(session, token) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")

    meat_storage = session.query(MeatStorage).filter(
        MeatStorage.deleted_at == None).all()
    if (meat_storage is not None):
        return ApiResponse(status_code=200, message="Get all meat storage guideline data", data=meat_storage)

    return ApiResponse(status_code=404, message="No data found. ")


def get_meat_storage_by_id(session, token, id_guide) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=401, message="Invalid or expired token.")
    selected_guide = session.query(MeatStorage).filter(
        MeatStorage.guide_id == id_guide and MeatStorage.deleted_at == None).first()
    if selected_guide is not None:
        return ApiResponse(status_code=200, message="Storage guide success", data=selected_guide)
    return ApiResponse(status_code=404, message="Storage guide not found.")


def create_new_guide(session, token, guide) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=403, message='Invalid or expired token.')
    current_time = datetime.now()
    new_guide = MeatStorage(
        process_type=guide.process_type,
        meat_type=guide.meat_type,
        animal_type=guide.animal_type,
        temperature=guide.temperature,
        storage_time=guide.storage_time,
        created_at=current_time
    )
    session.add(new_guide)
    session.commit()
    return ApiResponse(status_code=200, message="New storage guide have been added.")
