from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from db.database import Base

class InboundRecord(Base):
    """入库记录模型"""
    __tablename__ = "inbound_records"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, comment='主键ID')
    inbound_code = Column(String(50), nullable=False, index=True, comment='入库编号')
    product_id = Column(Integer, nullable=False, index=True, comment='产品ID')
    supplier_id = Column(Integer, nullable=False, index=True, comment='供应商ID')
    warehouse_id = Column(Integer, nullable=False, index=True, comment='仓库ID')
    location_id = Column(Integer, nullable=False, index=True, comment='库位ID')
    inbound_quantity = Column(Integer, nullable=False, default=0, comment='入库数量')
    waste_quantity = Column(Integer, nullable=False, default=0, comment='作废数量')
    remarks = Column(Text, nullable=True, comment='备注')
    inbound_time = Column(DateTime, nullable=True, index=True, comment='入库时间')
    inbound_person = Column(String(100), nullable=True, comment='入库人')
    inbound_person_contact = Column(String(100), nullable=True, comment='入库人联系方式')
    status = Column(Integer, nullable=False, default=1, index=True, comment='状态：1正常，2弃用')
    created_time = Column(DateTime, default=datetime.now, comment='创建时间')
    created_id = Column(Integer, nullable=False, default=0, comment='创建用户ID')
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    updated_id = Column(Integer, nullable=False, default=0, comment='更新用户ID')
    is_deleted = Column(Integer, nullable=False, default=0, index=True, comment='是否删除：0未删除，1已删除')