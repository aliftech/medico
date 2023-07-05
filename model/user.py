from sqlalchemy.schema import Column
from sqlalchemy.types import String, Integer, Enum, DateTime
from config.database import Base
import enum
from sqlalchemy.orm import relationship

class UserStatus(str, enum.Enum):
    active = "active"
    inactive = "inactive"

class UserData(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)
    status = Column(Enum(UserStatus))
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)

    user_profile = relationship("UserProfiles", lazy="joined")