from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.meat_assesment import classify_image_meat_assesment

meat_assesment = APIRouter()


class MEAT_ASSESMENT:
    @meat_assesment.post("/meat_assesment/predict")
    def predict_image(session: Session = Depends(get_db), token: str = Depends(JWTBearer()), file: UploadFile = File(...)):
        data = classify_image_meat_assesment(session, token, file)
        return data
