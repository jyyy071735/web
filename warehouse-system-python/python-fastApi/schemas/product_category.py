from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class ProductCategoryBase(BaseModel):
    """产品分类基础模型"""
    category_name: str
    sort_order: int = 0
    status: int = 1
    remark: Optional[str] = None

class ProductCategoryCreate(BaseModel):
    """创建产品分类模型"""
    category_name: str
    sort_order: int = 0
    status: int = 1
    remark: Optional[str] = None

class ProductCategoryUpdate(BaseModel):
    """更新产品分类模型"""
    category_name: Optional[str] = None
    sort_order: Optional[int] = None
    status: Optional[int] = None
    remark: Optional[str] = None

class ProductCategoryInDB(ProductCategoryBase):
    """数据库产品分类模型"""
    id: int
    created_time: Optional[datetime] = None
    updated_time: Optional[datetime] = None
    created_id: int = 0
    updated_id: int = 0
    is_deleted: int = 0

    class Config:
        from_attributes = True

class ProductCategoryResponse(ProductCategoryInDB):
    """产品分类响应模型"""
    pass

class ProductCategoryListResponse(BaseModel):
    """产品分类列表响应模型"""
    total: int
    items: List[ProductCategoryResponse]

class ProductCategorySearchRequest(BaseModel):
    """产品分类搜索请求模型"""
    category_name: Optional[str] = None
    status: Optional[int] = None