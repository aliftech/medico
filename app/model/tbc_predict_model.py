from sqlalchemy.schema import Column
from sqlalchemy.types import String, Integer, DateTime, Text
from core.config.database import Base

class UserImageTBC(Base):
    __tablename__ = "user_image_tbc"
    image_id = Column(Integer, primary_key=True, index=True)
    image_class = Column(String)
    image = Column(Text)
    created_by = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)