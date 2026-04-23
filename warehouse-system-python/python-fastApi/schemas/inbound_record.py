from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, field_serializer

class InboundRecordBase(BaseModel):
    """入库记录基础模型"""
    inbound_code: str
    product_id: int
    supplier_id: int
    warehouse_id: int
    location_id: int
    inbound_quantity: int = 0
    waste_quantity: int = 0
    remarks: Optional[str] = None
    inbound_time: Optional[datetime] = None
    inbound_person: Optional[str] = None
    inbound_person_contact: Optional[str] = None
    status: int = 1

    # 时间字段格式化
    @field_serializer('inbound_time')
    def serialize_datetime(self, dt: Optional[datetime], _info):
        if dt is None:
            return None
        return dt.strftime("%Y-%m-%d %H:%M:%S")

class InboundRecordCreate(BaseModel):
    """创建入库记录模型"""
    product_id: int = Field(..., gt=0, description="产品ID")
    supplier_id: int = Field(..., gt=0, description="供应商ID")
    warehouse_id: int = Field(..., gt=0, description="仓库ID")
    location_id: int = Field(..., gt=0, description="库位ID")
    inbound_quantity: int = Field(0, ge=0, description="入库数量")
    waste_quantity: int = Field(0, ge=0, description="作废数量")
    remarks: Optional[str] = Field(None, description="备注")
    inbound_time: Optional[datetime] = Field(None, description="入库时间")
    inbound_person: Optional[str] = Field(None, max_length=100, description="入库人")
    inbound_person_contact: Optional[str] = Field(None, max_length=100, description="入库人联系方式")
    status: int = Field(1, description="状态：1正常，2弃用")

class InboundRecordUpdate(BaseModel):
    """更新入库记录模型"""
    product_id: Optional[int] = Field(None, gt=0, description="产品ID")
    supplier_id: Optional[int] = Field(None, gt=0, description="供应商ID")
    warehouse_id: Optional[int] = Field(None, gt=0, description="仓库ID")
    location_id: Optional[int] = Field(None, gt=0, description="库位ID")
    inbound_quantity: Optional[int] = Field(None, ge=0, description="入库数量")
    waste_quantity: Optional[int] = Field(None, ge=0, description="作废数量")
    remarks: Optional[str] = Field(None, description="备注")
    inbound_time: Optional[datetime] = Field(None, description="入库时间")
    inbound_person: Optional[str] = Field(None, max_length=100, description="入库人")
    inbound_person_contact: Optional[str] = Field(None, max_length=100, description="入库人联系方式")
    status: Optional[int] = Field(None, description="状态：1正常，2弃用")

class InboundRecordInDB(InboundRecordBase):
    """数据库中的入库记录模型"""
    id: int
    created_time: Optional[datetime] = None
    updated_time: Optional[datetime] = None
    created_id: int = 0
    updated_id: int = 0
    is_deleted: int = 0

    class Config:
        from_attributes = True

    # 时间字段格式化
    @field_serializer('created_time', 'updated_time')
    def serialize_datetime(self, dt: Optional[datetime], _info):
        if dt is None:
            return None
        return dt.strftime("%Y-%m-%d %H:%M:%S")

class InboundRecordResponse(InboundRecordInDB):
    """入库记录响应模型"""
    product_name: Optional[str] = None
    supplier_name: Optional[str] = None
    warehouse_name: Optional[str] = None
    location_name: Optional[str] = None

    # 入库时间格式化
    @field_serializer('inbound_time')
    def serialize_inbound_time(self, dt: Optional[datetime], _info):
        if dt is None:
            return None
        return dt.strftime("%Y-%m-%d %H:%M:%S")

class InboundRecordListResponse(BaseModel):
    """入库记录列表响应模型"""
    total: int
    items: List[InboundRecordResponse]

class InboundRecordSearchRequest(BaseModel):
    """入库记录搜索请求模型"""
    inbound_code: Optional[str] = Field(None, description="入库编号")
    product_name: Optional[str] = Field(None, description="产品名称")
    supplier_name: Optional[str] = Field(None, description="供应商名称")
    warehouse_name: Optional[str] = Field(None, description="仓库名称")
    inbound_person: Optional[str] = Field(None, description="入库人")
    status: Optional[int] = Field(None, description="状态")
    start_time: Optional[datetime] = Field(None, description="开始时间")
    end_time: Optional[datetime] = Field(None, description="结束时间")

class WarehousePositionOption(BaseModel):
    """库位选项模型"""
    id: int
    position_name: str
    position_code: Optional[str] = None

class DropdownOptions(BaseModel):
    """下拉选项模型"""
    products: List[dict] = []
    suppliers: List[dict] = []
    warehouses: List[dict] = []
    positions: List[WarehousePositionOption] = []