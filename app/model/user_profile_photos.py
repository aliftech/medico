from sqlalchemy.schema import Column
from sqlalchemy.types import Integer, DateTime, Text
from core.config.database import Base

class UserProfilePhotoModel(Base):
    __tablename__ = "user_profile_photos"
    photo_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    photo = Column(Text)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)