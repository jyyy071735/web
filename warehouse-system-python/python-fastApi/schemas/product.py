from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from decimal import Decimal

class ProductBase(BaseModel):
    """产品基础模型"""
    product_code: Optional[str] = None
    product_name: str
    category_id: Optional[int] = None
    short_name: Optional[str] = None
    model: Optional[str] = None
    brand: Optional[str] = None
    stock_quantity: int = 0
    purchase_price: Decimal = Decimal('0.00')
    sale_price: Decimal = Decimal('0.00')
    status: int = 1
    unit: Optional[str] = None
    remark: Optional[str] = None

class ProductCreate(BaseModel):
    """创建产品模型"""
    product_code: Optional[str] = Field(None, max_length=50, description="产品编码")
    product_name: str = Field(..., min_length=1, max_length=100, description="产品名称")
    category_id: Optional[int] = Field(None, description="产品分类ID")
    short_name: Optional[str] = Field(None, max_length=50, description="简称")
    model: Optional[str] = Field(None, max_length=50, description="型号")
    brand: Optional[str] = Field(None, max_length=50, description="品牌")
    stock_quantity: int = Field(0, ge=0, description="库存数量")
    purchase_price: Decimal = Field(Decimal('0.00'), ge=0, description="进价")
    sale_price: Decimal = Field(Decimal('0.00'), ge=0, description="售价")
    status: int = Field(1, description="状态：1正常，2停产，3停售")
    unit: Optional[str] = Field(None, max_length=20, description="单位")
    remark: Optional[str] = Field(None, description="备注")

class ProductUpdate(BaseModel):
    """更新产品模型"""
    product_code: Optional[str] = Field(None, max_length=50, description="产品编码")
    product_name: Optional[str] = Field(None, min_length=1, max_length=100, description="产品名称")
    category_id: Optional[int] = Field(None, description="产品分类ID")
    short_name: Optional[str] = Field(None, max_length=50, description="简称")
    model: Optional[str] = Field(None, max_length=50, description="型号")
    brand: Optional[str] = Field(None, max_length=50, description="品牌")
    stock_quantity: Optional[int] = Field(None, ge=0, description="库存数量")
    purchase_price: Optional[Decimal] = Field(None, ge=0, description="进价")
    sale_price: Optional[Decimal] = Field(None, ge=0, description="售价")
    status: Optional[int] = Field(None, description="状态：1正常，2停产，3停售")
    unit: Optional[str] = Field(None, max_length=20, description="单位")
    remark: Optional[str] = Field(None, description="备注")

class ProductInDB(ProductBase):
    """数据库产品模型"""
    id: int
    created_time: Optional[datetime] = None
    updated_time: Optional[datetime] = None
    created_id: int = 0
    updated_id: int = 0
    is_deleted: int = 0

    class Config:
        from_attributes = True

class ProductResponse(ProductInDB):
    """产品响应模型"""
    # 添加分类名称字段用于显示
    category_name: Optional[str] = None

class ProductListResponse(BaseModel):
    """产品列表响应模型"""
    total: int
    items: List[ProductResponse]

class ProductSearchRequest(BaseModel):
    """产品搜索请求模型"""
    product_name: Optional[str] = None
    product_code: Optional[str] = None
    category_id: Optional[int] = None
    brand: Optional[str] = None
    status: Optional[int] = None