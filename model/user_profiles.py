from sqlalchemy.schema import Column, ForeignKey
from sqlalchemy.types import String, Integer, DateTime, Text
from sqlalchemy.orm import relationship
from config.database import Base

class UserProfiles(Base):
    __tablename__ = "user_profiles"
    profile_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    address =  Column(Text)
    phone_number = Column(String)
    gender = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)

    user_data = relationship("UserData", lazy="joined")