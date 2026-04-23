from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from db.database import Base
from datetime import datetime

class Supplier(Base):
    """
    供应商数据模型
    """
    __tablename__ = "suppliers"
    
    id = Column(Integer, primary_key=True, index=True, comment="供应商编号")
    supplier_name = Column(String(100), nullable=False, comment="供应商名称")
    supplier_short_name = Column(String(50), nullable=True, comment="供应商简称")
    contact_person = Column(String(50), nullable=True, comment="联系人")
    contact_phone = Column(String(20), nullable=True, comment="联系电话")
    address = Column(String(255), nullable=True, comment="地址")
    salesperson = Column(String(50), nullable=True, comment="业务员")
    salesperson_phone = Column(String(20), nullable=True, comment="业务员联系电话")
    industry = Column(String(100), nullable=True, comment="行业")
    remark = Column(Text, nullable=True, comment="备注")
    created_time = Column(DateTime, default=datetime.now, comment="创建时间")
    created_id = Column(Integer, default=0, comment="创建用户ID")
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
    updated_id = Column(Integer, default=0, comment="更新用户ID")
    is_deleted = Column(Boolean, default=False, comment="是否删除")
    
    def __repr__(self):
        return f"<Supplier(id={self.id}, supplier_name='{self.supplier_name}', contact_person='{self.contact_person}')>"