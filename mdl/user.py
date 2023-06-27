from sqlalchemy import (
    Column,
    Integer,
    MetaData,
    String,
    Table,
)
from sqlalchemy.sql.sqltypes import Date, Enum

metadata = MetaData()
User = Table(
    "users", metadata,
    Column('user_id', Integer, primary_key=True),
    Column('name', String(255), nullable=False),
    Column('email', String(255)),
    Column('password', String(255)),
    Column('status', Enum('active', 'inactive', name='user_status')),
    Column('created_at', Date()),
    Column('updated_at', Date()),
    Column('deleted_at', Date())
)