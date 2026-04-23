from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from db.database import Base

class ProductCategory(Base):
    """产品分类模型"""
    __tablename__ = "product_categories"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, comment='分类编号')
    category_name = Column(String(100), nullable=False, index=True, comment='分类名称')
    sort_order = Column(Integer, nullable=False, default=0, index=True, comment='序号')
    status = Column(Integer, nullable=False, default=1, index=True, comment='状态：1正常，0禁用')
    remark = Column(Text, nullable=True, comment='备注')
    created_time = Column(DateTime, default=datetime.now, comment='创建时间')
    created_id = Column(Integer, nullable=False, default=0, comment='创建用户ID')
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    updated_id = Column(Integer, nullable=False, default=0, comment='更新用户ID')
    is_deleted = Column(Integer, nullable=False, default=0, index=True, comment='是否删除')