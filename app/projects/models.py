from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.dbx import Base

class Projects(Base):
    __tablename__ = "project_table"

    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String(100), nullable=False)
    whatsapp_no = Column(String(20), nullable=False)
    mobile_no = Column(String(20), nullable=False)
    email_addr = Column(String(50), nullable=False)
    project_name = Column(String(100), nullable=False)
    project_logo = Column(String(100), nullable=False)
    host_name = Column(String(100), nullable=False)
    db_name = Column(String(50), nullable=False)
    db_password = Column(String(50), nullable=False)
    db_username = Column(String(50), nullable=False)
    live_url = Column(String(100), nullable=False)
    table_name = Column(String(50), nullable=False)
    is_project_live = Column(Boolean, default=True)
    renewal_date = Column(DateTime)
    is_active = Column(Boolean, default=True)
    is_delete = Column(Boolean, default=False)
    delete_remark = Column(String(250))
    addedon = Column(DateTime, nullable=False, server_default=func.now())
    deletedon = Column(DateTime, nullable=True)
    modifiedon = Column(DateTime, nullable=True)
