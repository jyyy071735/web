from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class AdminLogin(BaseModel):
    username: str
    password: str

class AdminBase(BaseModel):
    username: str
    nickname: str
    is_super: bool = False

class AdminCreate(BaseModel):
    username: str
    nickname: str
    password: str

class AdminUpdate(BaseModel):
    nickname: str

class AdminInDB(AdminBase):
    id: int
    created_time: Optional[datetime] = None  # 设为可选，防止数据库中NULL值导致验证失败
    updated_time: Optional[datetime] = None  # 设为可选，防止数据库中NULL值导致验证失败

    class Config:
        from_attributes = True

class AdminResponse(AdminInDB):
    pass

class AdminListResponse(BaseModel):
    total: int
    items: List[AdminResponse]

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"