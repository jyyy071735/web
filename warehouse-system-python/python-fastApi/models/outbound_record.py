from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base

class OutboundRecord(Base):
    """出库记录模型"""
    __tablename__ = "outbound_records"

    # 主键
    id = Column(Integer, primary_key=True, index=True, autoincrement=True, comment="主键ID")
    # 出库编号
    outbound_code = Column(String(50), nullable=False, index=True, comment="出库编号")
    # 产品ID
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False, index=True, comment="产品ID")
    # 客户ID
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False, index=True, comment="客户ID")
    # 出库数量
    outbound_quantity = Column(Integer, nullable=True, default=0, comment="出库数量")
    # 备注
    remarks = Column(Text, nullable=True, comment="备注")
    # 出库时间
    outbound_time = Column(DateTime, nullable=True, comment="出库时间")
    # 出库人
    outbound_person = Column(String(100), nullable=True, comment="出库人")
    # 出库人联系方式
    outbound_person_contact = Column(String(100), nullable=True, comment="出库人联系方式")
    # 状态：1正常，2弃用
    status = Column(Integer, nullable=True, default=1, index=True, comment="状态：1正常，2弃用")
    # 客户接收人
    customer_receiver = Column(String(100), nullable=True, comment="客户接收人")
    # 客户接收人电话
    customer_receiver_phone = Column(String(20), nullable=True, comment="客户接收人电话")
    # 仓库ID
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=False, index=True, comment="仓库ID")
    # 库位ID
    location_id = Column(Integer, ForeignKey("warehouse_positions.id"), nullable=False, index=True, comment="库位ID")
    # 创建时间
    created_time = Column(DateTime, nullable=True, default=datetime.now, comment="创建时间")
    # 创建用户ID
    created_id = Column(Integer, nullable=True, default=0, comment="创建用户ID")
    # 更新时间
    updated_time = Column(DateTime, nullable=True, onupdate=datetime.now, comment="更新时间")
    # 更新用户ID
    updated_id = Column(Integer, nullable=True, default=0, comment="更新用户ID")
    # 是否删除：0未删除，1已删除
    is_deleted = Column(Integer, nullable=True, default=0, comment="是否删除：0未删除，1已删除")

    # 关联关系
    product = relationship("Product", backref="outbound_records")
    customer = relationship("Customer", backref="outbound_records")
    warehouse = relationship("Warehouse", backref="outbound_records")
    location = relationship("WarehousePosition", backref="outbound_records")