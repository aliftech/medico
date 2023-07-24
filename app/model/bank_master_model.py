from sqlalchemy.schema import Column
from sqlalchemy.types import String, Integer, Text, DateTime
from core.config.database import Base

class BankMasterModel(Base):
    __tablename__ = "bank_masters"
    id_bank  = Column(Integer, primary_key=True, index=True)
    bank_code = Column(String)
    bank_name = Column(String)
    bank_street = Column(Text)
    phone = Column(String)
    fax = Column(String)
    website = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    deleted_at = Column(DateTime)