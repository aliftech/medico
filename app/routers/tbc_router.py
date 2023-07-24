from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from core.config.database import get_db
from core.auth.bearer import JWTBearer
from app.controllers.tbc_predict import classify_image_tbc

tbc = APIRouter()

class TBC:
    @tbc.post("/tbc/predict")
    def predict_image(session: Session = Depends(get_db), token: str = Depends(JWTBearer()), file: UploadFile = File(...)):
        data = classify_image_tbc(session, token, file)
        return data