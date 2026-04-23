from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from db.database import Base

class WarehousePosition(Base):
    """库位模型"""
    __tablename__ = "warehouse_positions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, comment='仓位编号')
    position_name = Column(String(100), nullable=False, index=True, comment='仓位名称')
    position_code = Column(String(50), nullable=True, index=True, comment='仓位编码')
    status = Column(Integer, nullable=False, default=1, index=True, comment='状态：1正常，0禁用')
    remark = Column(Text, nullable=True, comment='备注')
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'), nullable=True, index=True, comment='仓库ID')
    created_time = Column(DateTime, default=datetime.now, comment='创建时间')
    created_id = Column(Integer, nullable=False, default=0, comment='创建用户ID')
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    updated_id = Column(Integer, nullable=False, default=0, comment='更新用户ID')
    is_deleted = Column(Integer, nullable=False, default=0, index=True, comment='是否删除')
    
    # 关联关系
    warehouse = relationship("Warehouse", back_populates="positions")