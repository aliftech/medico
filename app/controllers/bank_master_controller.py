from datetime import datetime
from math import ceil
from app.model.bank_master_model import BankMasterModel
from core.helper.response import ApiResponse
from core.auth.token import decodeJWT
from app.schemas.bank_master_schema import BankMasterPagination
from decouple import config
import posixpath

def get_all_banks(session, token: str, limit: int, offset: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    query = session.query(BankMasterModel).filter(BankMasterModel.deleted_at == None)
    total_banks = query.count()
    all_banks = query.offset(offset).limit(limit).all()

    if all_banks is not None: 
        pagination = BankMasterPagination(limit=limit, offset=offset, next_page=0, next_page_url="", prev_page=0, prev_page_url="", total_banks=total_banks, total_pages=0)

        # Calculate next and previous page offsets
        next_offset = offset + limit
        prev_offset = max(offset - limit, 0)

        # Calculate total pages
        total_pages = ceil(total_banks / limit)

        base_url = config("base_url")  # Replace with your actual base URL
        next_url = base_url + posixpath.join("banks", "offset", str(next_offset))
        prev_url = base_url + posixpath.join("banks", "offset", str(prev_offset))

        # Add next and previous page information to the pagination object
        if next_offset < total_banks:
            pagination.next_page = next_offset // limit
            pagination.next_page_url = next_url
        if prev_offset >= 0:
            pagination.prev_page = prev_offset // limit
            pagination.prev_page_url = prev_url
        pagination.total_pages = total_pages

        return ApiResponse(status_code=200, message="Success", data=all_banks, pagination=pagination)
    
    return ApiResponse(status_code=404, message="Data not found.")

def get_bank_by_id(session, token: str, id_bank: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    selected_bank = session.query(BankMasterModel).filter(BankMasterModel.id_bank == id_bank and BankMasterModel.deleted_at == None).first()
    if selected_bank is not None:
        return ApiResponse(status_code=200, message="Success.", data=selected_bank)
    
    return ApiResponse(status_code=404, message="Bank not found.")

def get_bank_by_code(session, token: str, bank_code: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    selected_bank = session.query(BankMasterModel).filter(BankMasterModel.bank_code == bank_code and BankMasterModel.deleted_at == None).first()
    if selected_bank is not None:
        return ApiResponse(status_code=200, message="Success.", data=selected_bank)
    
    return ApiResponse(status_code=404, message="Bank not found.")

def create_new_bank(session, token: str, bank) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    bank_data = session.query(BankMasterModel).filter(BankMasterModel.bank_code == bank.bank_code and BankMasterModel.deleted_at == None).first()
    if bank_data is not None:
        return ApiResponse(status_code=400, message="Bank code have been used. ")
    
    current_time = datetime.now()
    new_bank = BankMasterModel(
        bank_code = bank.bank_code,
        bank_name = bank.bank_name,
        bank_street	= bank.bank_street,
        phone = bank.phone,
        fax = bank.fax,
        website = bank.website,
        created_at = current_time
    )

    session.add(new_bank)
    session.commit()

    return ApiResponse(status_code=200, message="Bank created successfully.")

def update_bank(session, token: str, bank, id_bank: int) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    
    data_bank = session.query(BankMasterModel).filter(BankMasterModel.id_bank == id_bank and BankMasterModel.deleted_at == None).first()
    if data_bank is not None:
        current_time = datetime.now()
        data_bank.bank_code = bank.bank_code,
        data_bank.bank_name = bank.bank_name,
        data_bank.bank_street	= bank.bank_street,
        data_bank.phone = bank.phone,
        data_bank.fax = bank.fax,
        data_bank.website = bank.website,
        data_bank.updated_at = current_time
        session.commit()
        session.refresh(data_bank)

        return ApiResponse(status_code=200, message="Bank updated successfully.")
    
    return ApiResponse(status_code=404, message="Bank not found.")

def delete_bank(session, token: str, id_bank) -> ApiResponse:
    decoded_token = decodeJWT(token)
    if not decoded_token:
        return ApiResponse(status_code=400, message="Invalid or expired token.")
    data_bank = session.query(BankMasterModel).filter(BankMasterModel.id_bank == id_bank and BankMasterModel.deleted_at == None).first()

    if data_bank is not None:
        current_time = datetime.now()
        data_bank.deleted_at = current_time
        session.commit()
        session.refresh(data_bank)
        
        return ApiResponse(status_code=200, message="Bank deleted successfully.")
    
    return ApiResponse(status_code=404, message="Bank not found.")