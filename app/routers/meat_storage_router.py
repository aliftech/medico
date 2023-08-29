from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from app.schemas.meat_storage_schema import CreateMeatStorage
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.meat_storage_controller import get_all_meat_storage, get_meat_storage_by_id, create_new_guide


router = APIRouter()


class MeatStorage:
    @router.get('/meat/storage')
    def get_all_storage(session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_all_meat_storage(session, token)
        return data

    @router.get('/meat/storage/{guide_id}')
    def get_storage_guide_by_id(guide_id: int = Path(..., description="ID of storage guide"), session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = get_meat_storage_by_id(session, token, guide_id)
        return data

    @router.post('/meat/storage')
    def create_new_storage(guide: CreateMeatStorage, session: Session = Depends(get_db), token: str = Depends(JWTBearer())):
        data = create_new_guide(session, token, guide)
        return data
