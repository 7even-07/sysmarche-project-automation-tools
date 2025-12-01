from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email_addr: str
    password: str

    model_config = {"extra": "forbid"}

class UserOut(BaseModel):
    id: int
    username: str
    email_addr: EmailStr
    is_active: Optional[bool] = None
    is_delete: Optional[bool] = None
    is_superuser: Optional[bool] = None
    delete_remark: Optional[str] = None
    addedon: Optional[datetime] = None
    modifiedon: Optional[datetime] = None
    deletedon: Optional[datetime] = None

    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: str
    exp: int

    model_config = {"extra": "ignore"}
    