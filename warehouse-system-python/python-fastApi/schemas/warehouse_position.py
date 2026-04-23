from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class WarehousePositionBase(BaseModel):
    """库位基础模型"""
    position_name: str
    position_code: Optional[str] = None
    status: int = 1
    remark: Optional[str] = None
    warehouse_id: Optional[int] = None

class WarehousePositionCreate(BaseModel):
    """创建库位模型"""
    position_name: str
    position_code: Optional[str] = None
    status: int = 1
    remark: Optional[str] = None
    warehouse_id: int

class WarehousePositionUpdate(BaseModel):
    """更新库位模型"""
    position_name: Optional[str] = None
    position_code: Optional[str] = None
    status: Optional[int] = None
    remark: Optional[str] = None
    warehouse_id: Optional[int] = None

class WarehousePositionInDB(WarehousePositionBase):
    """数据库库位模型"""
    id: int
    created_time: Optional[datetime] = None
    updated_time: Optional[datetime] = None
    created_id: int = 0
    updated_id: int = 0
    is_deleted: int = 0

    class Config:
        from_attributes = True

class WarehousePositionResponse(WarehousePositionInDB):
    """库位响应模型"""
    pass

class WarehousePositionListResponse(BaseModel):
    """库位列表响应模型"""
    total: int
    items: List[WarehousePositionResponse]
    page: int
    page_size: int

class WarehousePositionSearchRequest(BaseModel):
    """库位搜索请求模型"""
    position_name: Optional[str] = None
    warehouse_id: Optional[int] = None
    page: int = 1
    page_size: int = 10