from sqlalchemy.schema import Column
from sqlalchemy.types import String, Integer, Text, DateTime
from core.config.database import Base


class MeatStorage(Base):
    __tablename__ = "meat_storage_guidelines"
    guide_id = Column(Integer, primary_key=True, index=True)
    process_type = Column(String)
    meat_type = Column(String)
    animal_type = Column(String)
    temperature = Column(String)
    storage_time = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)
