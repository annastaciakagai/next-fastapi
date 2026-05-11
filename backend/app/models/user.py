from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy import Identity
from  app.db.base import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, Identity(start=100, increment=1) ,primary_key=True)
    fullname = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String)
