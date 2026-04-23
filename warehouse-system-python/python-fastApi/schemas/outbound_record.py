from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_serializer

# 出库记录基础模型
class OutboundRecordBase(BaseModel):
    """出库记录基础模型"""
    product_id: int = Field(..., description="产品ID")
    customer_id: int = Field(..., description="客户ID")
    outbound_quantity: int = Field(default=0, description="出库数量")
    remarks: Optional[str] = Field(None, description="备注")
    outbound_time: Optional[datetime] = Field(None, description="出库时间")
    outbound_person: Optional[str] = Field(None, description="出库人")
    outbound_person_contact: Optional[str] = Field(None, description="出库人联系方式")
    status: int = Field(default=1, description="状态：1正常，2弃用")
    customer_receiver: Optional[str] = Field(None, description="客户接收人")
    customer_receiver_phone: Optional[str] = Field(None, description="客户接收人电话")
    warehouse_id: int = Field(..., description="仓库ID")
    location_id: int = Field(..., description="库位ID")

    # 格式化出库时间
    @field_serializer('outbound_time')
    def serialize_datetime(self, dt: datetime | None) -> str | None:
        if dt is None:
            return None
        return dt.strftime("%Y-%m-%d %H:%M:%S")

# 创建出库记录请求模型
class OutboundRecordCreate(OutboundRecordBase):
    """创建出库记录请求模型"""
    pass

# 更新出库记录请求模型
class OutboundRecordUpdate(BaseModel):
    """更新出库记录请求模型"""
    status: Optional[int] = Field(None, description="状态：1正常，2弃用")
    remarks: Optional[str] = Field(None, description="备注")

# 出库记录数据库模型
class OutboundRecordInDB(OutboundRecordBase):
    """出库记录数据库模型"""
    id: int
    outbound_code: str
    created_time: Optional[datetime]
    updated_time: Optional[datetime]
    created_id: Optional[int] = 0
    updated_id: Optional[int] = 0
    is_deleted: Optional[int] = 0

    # 格式化创建时间和更新时间
    @field_serializer('created_time')
    def serialize_created_time(self, dt: datetime | None) -> str | None:
        if dt is None:
            return None
        return dt.strftime("%Y-%m-%d %H:%M:%S")

    @field_serializer('updated_time')
    def serialize_updated_time(self, dt: datetime | None) -> str | None:
        if dt is None:
            return None
        return dt.strftime("%Y-%m-%d %H:%M:%S")

    class Config:
        from_attributes = True

# 出库记录响应模型
class OutboundRecordResponse(OutboundRecordInDB):
    """出库记录响应模型"""
    pass

# 出库记录列表查询参数模型
class OutboundRecordQuery(BaseModel):
    """出库记录列表查询参数模型"""
    outbound_code: Optional[str] = None
    product_id: Optional[str] = None
    customer_id: Optional[str] = None
    warehouse_id: Optional[str] = None
    location_id: Optional[str] = None
    status: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None

    class Config:
        from_attributes = True