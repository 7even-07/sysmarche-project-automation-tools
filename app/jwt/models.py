from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.dbx import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    email_addr = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    plane_password = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    is_delete = Column(Boolean, default=False)
    is_superuser = Column(Boolean, default=False)
    delete_remark = Column(String(255), nullable=True)
    addedon = Column(DateTime, server_default=func.now())
    modifiedon = Column(DateTime, nullable=True)
    deletedon = Column(DateTime, nullable=True)