from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class SupplierCreate(BaseModel):
    """
    创建供应商请求模式
    """
    supplier_name: str = Field(..., min_length=1, max_length=100, description="供应商名称")
    supplier_short_name: Optional[str] = Field(None, max_length=50, description="供应商简称")
    contact_person: Optional[str] = Field(None, max_length=50, description="联系人")
    contact_phone: Optional[str] = Field(None, max_length=20, description="联系电话")
    address: Optional[str] = Field(None, max_length=255, description="地址")
    salesperson: Optional[str] = Field(None, max_length=50, description="业务员")
    salesperson_phone: Optional[str] = Field(None, max_length=20, description="业务员联系电话")
    industry: Optional[str] = Field(None, max_length=100, description="行业")
    remark: Optional[str] = Field(None, description="备注")

class SupplierUpdate(BaseModel):
    """
    更新供应商请求模式
    """
    supplier_name: Optional[str] = Field(None, min_length=1, max_length=100, description="供应商名称")
    supplier_short_name: Optional[str] = Field(None, max_length=50, description="供应商简称")
    contact_person: Optional[str] = Field(None, max_length=50, description="联系人")
    contact_phone: Optional[str] = Field(None, max_length=20, description="联系电话")
    address: Optional[str] = Field(None, max_length=255, description="地址")
    salesperson: Optional[str] = Field(None, max_length=50, description="业务员")
    salesperson_phone: Optional[str] = Field(None, max_length=20, description="业务员联系电话")
    industry: Optional[str] = Field(None, max_length=100, description="行业")
    remark: Optional[str] = Field(None, description="备注")

class SupplierResponse(BaseModel):
    """
    供应商响应模式
    """
    id: int = Field(..., description="供应商编号")
    supplier_name: str = Field(..., description="供应商名称")
    supplier_short_name: Optional[str] = Field(None, description="供应商简称")
    contact_person: Optional[str] = Field(None, description="联系人")
    contact_phone: Optional[str] = Field(None, description="联系电话")
    address: Optional[str] = Field(None, description="地址")
    salesperson: Optional[str] = Field(None, description="业务员")
    salesperson_phone: Optional[str] = Field(None, description="业务员联系电话")
    industry: Optional[str] = Field(None, description="行业")
    remark: Optional[str] = Field(None, description="备注")
    created_time: Optional[datetime] = Field(None, description="创建时间")
    updated_time: Optional[datetime] = Field(None, description="更新时间")
    
    class Config:
        from_attributes = True

class SupplierListQuery(BaseModel):
    """
    供应商列表查询参数模式
    """
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(10, ge=1, le=100, description="每页数量")
    supplier_name: Optional[str] = Field(None, description="供应商名称筛选")
    contact_person: Optional[str] = Field(None, description="联系人筛选")
    industry: Optional[str] = Field(None, description="行业筛选")