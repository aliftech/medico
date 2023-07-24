from sqlalchemy.schema import Column
from sqlalchemy.types import Integer, String, Text, DateTime
from core.config.database import Base

class UserBanksModel(Base):
    __tablename__ = "user_banks"
    bank_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    bank_code = Column(Integer)
    account_number = Column(Integer)
    account_name = Column(String)
    bank_street = Column(Text)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)