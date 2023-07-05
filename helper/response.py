from fastapi import HTTPException
from typing import Any, Dict

class ApiResponse:
    def __init__(self, status_code: int, message: str, data: Any = None, pagination: Any = None):
        self.status_code = status_code
        self.message = message
        self.data = data
        self.pagination = pagination

    def as_dict(self) -> Dict[str, Any]:
        response_dict = {
            'status_code': self.status_code,
            'message': self.message,
            'data': self.data,
            'pagination': self.pagination
        }
        return response_dict

def create_api_exception(response: ApiResponse) -> HTTPException:
    return HTTPException(status_code=response.status_code, detail=response.as_dict())
