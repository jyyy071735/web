from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class WarehouseBase(BaseModel):
    """仓库基础模型"""
    warehouse_code: str
    warehouse_name: str
    status: int = 1
    remark: Optional[str] = None
    manager_name: Optional[str] = None
    manager_contact: Optional[str] = None
    warehouse_address: Optional[str] = None

class WarehouseCreate(BaseModel):
    """创建仓库模型"""
    warehouse_code: str
    warehouse_name: str
    status: int = 1
    remark: Optional[str] = None
    manager_name: Optional[str] = None
    manager_contact: Optional[str] = None
    warehouse_address: Optional[str] = None

class WarehouseUpdate(BaseModel):
    """更新仓库模型"""
    warehouse_code: Optional[str] = None
    warehouse_name: Optional[str] = None
    status: Optional[int] = None
    remark: Optional[str] = None
    manager_name: Optional[str] = None
    manager_contact: Optional[str] = None
    warehouse_address: Optional[str] = None

class WarehouseInDB(WarehouseBase):
    """数据库仓库模型"""
    id: int
    created_time: Optional[datetime] = None
    updated_time: Optional[datetime] = None
    created_id: int = 0
    updated_id: int = 0
    is_deleted: int = 0

    class Config:
        from_attributes = True

class WarehouseResponse(WarehouseInDB):
    """仓库响应模型"""
    pass

class WarehouseListResponse(BaseModel):
    """仓库列表响应模型"""
    total: int
    items: List[WarehouseResponse]

class WarehouseSearchRequest(BaseModel):
    """仓库搜索请求模型"""
    warehouse_name: Optional[str] = None