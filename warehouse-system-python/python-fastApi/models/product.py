from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Numeric, DateTime
from db.database import Base

class Product(Base):
    """产品模型"""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, comment='产品编号')
    product_code = Column(String(50), nullable=True, index=True, comment='产品编码')
    product_name = Column(String(100), nullable=False, index=True, comment='产品名称')
    category_id = Column(Integer, nullable=True, index=True, comment='产品分类ID')
    short_name = Column(String(50), nullable=True, comment='简称')
    model = Column(String(50), nullable=True, comment='型号')
    brand = Column(String(50), nullable=True, index=True, comment='品牌')
    stock_quantity = Column(Integer, nullable=False, default=0, comment='库存数量')
    purchase_price = Column(Numeric(10, 2), nullable=False, default=0.00, comment='进价')
    sale_price = Column(Numeric(10, 2), nullable=False, default=0.00, comment='售价')
    status = Column(Integer, nullable=False, default=1, index=True, comment='状态：1正常，2停产，3停售')
    unit = Column(String(20), nullable=True, comment='单位')
    remark = Column(Text, nullable=True, comment='备注')
    created_time = Column(DateTime, default=datetime.now, comment='创建时间')
    created_id = Column(Integer, nullable=False, default=0, comment='创建用户ID')
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    updated_id = Column(Integer, nullable=False, default=0, comment='更新用户ID')
    is_deleted = Column(Integer, nullable=False, default=0, index=True, comment='是否删除')