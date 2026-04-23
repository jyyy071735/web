from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from sqlalchemy.orm import relationship
from db.database import Base

class Warehouse(Base):
    """仓库模型"""
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, comment='仓库编号')
    warehouse_code = Column(String(50), unique=True, index=True, nullable=True, comment='仓库编码')
    warehouse_name = Column(String(100), nullable=False, index=True, comment='仓库名称')
    status = Column(Integer, nullable=False, default=1, index=True, comment='状态：1正常，0禁用')
    remark = Column(Text, nullable=True, comment='备注')
    manager_name = Column(String(50), nullable=True, index=True, comment='管理员姓名')
    manager_contact = Column(String(50), nullable=True, comment='管理员联系方式')
    warehouse_address = Column(String(255), nullable=True, comment='仓库地址')
    created_time = Column(DateTime, default=datetime.now, comment='创建时间')
    created_id = Column(Integer, nullable=False, default=0, comment='创建用户ID')
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    updated_id = Column(Integer, nullable=False, default=0, comment='更新用户ID')
    is_deleted = Column(Integer, nullable=False, default=0, index=True, comment='是否删除')
    
    # 关联关系
    positions = relationship("WarehousePosition", back_populates="warehouse")