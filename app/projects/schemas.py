from pydantic import BaseModel, validator, HttpUrl
from datetime import datetime
from typing import Optional
from app.utils import validators

class ProjectBase(BaseModel):
    client_name: str
    whatsapp_no: str
    mobile_no: str
    email_addr: str
    project_name: str
    project_logo: str
    host_name : str
    db_name: str
    db_password: str
    db_username: str
    live_url: HttpUrl
    table_name: str

    @validator("whatsapp_no")
    def check_whatsapp_no(cls, value):
        return validators.validate_whatsappp_no(value)
    
    @validator("mobile_no")
    def check_mobile_no(cls, value):
        return validators.validate_mobile_no(value)
    
    @validator("email_addr")
    def check_email_addr(cls, value):
        return validators.validate_email_addr(value)


class ProjectCreate(ProjectBase):
    renewal_date: Optional[datetime] = None

class ProjectList(BaseModel):
    id: int
    client_name: Optional[str] = None
    whatsapp_no: Optional[str] = None
    mobile_no: Optional[str] = None
    email_addr: Optional[str] = None
    project_name: Optional[str] = None
    project_logo: Optional[str] = None
    host_name: Optional[str] = None
    db_name: Optional[str] = None
    db_password: Optional[str] = None
    db_username: Optional[str] = None
    live_url: Optional[str] = None
    table_name: Optional[str] = None
    renewal_date: Optional[datetime] = None
    is_project_live: Optional[bool] = None
    addedon: Optional[datetime] = None
    is_active: Optional[bool] = None
    is_delete: Optional[bool] = None
    delete_remark: Optional[str] = None
    deletedon: Optional[datetime] = None
    modifiedon: Optional[datetime] = None

    class Config:
        orm_mode = True



class ProjectUpdate(BaseModel):
    client_name: Optional[str] = None
    whatsapp_no: Optional[str] = None
    mobile_no: Optional[str] = None
    email_addr: Optional[str] = None
    project_name: Optional[str] = None
    project_logo: Optional[str] = None
    host_name: Optional[str] = None
    db_name: Optional[str] = None
    db_password: Optional[str] = None
    db_username: Optional[str] = None
    live_url: Optional[str] = None
    table_name: Optional[str] = None
    renewal_date: Optional[datetime] = None

    @validator("whatsapp_no")
    def check_whatsapp_no(cls, value):
        return validators.validate_whatsappp_no(value)
    
    @validator("mobile_no")
    def check_mobile_no(cls, value):
        return validators.validate_mobile_no(value)
    
    @validator("email_addr")
    def check_email_addr(cls, value):
        return validators.validate_email_addr(value)

class ProjectOut(ProjectBase):
    id: int
    renewal_date: Optional[datetime]
    is_project_live: bool
    is_active: bool
    is_delete: bool
    delete_remark: Optional[str]
    addedon: datetime
    deletedon: Optional[datetime]
    modifiedon: Optional[datetime]

    class Config:
        from_attributes = True