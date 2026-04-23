from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from db.database import Base

class Admin(Base):
    __tablename__ = "admin"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False, comment='用户名')
    password = Column(String(32), nullable=False, comment='密码')  # 存储MD5加密后的密码
    nickname = Column(String(50), nullable=False, comment='昵称')
    is_super = Column(Boolean, nullable=False, default=False, comment='是否为超级管理员：0-否，1-是')
    created_time = Column(DateTime, default=datetime.now, comment='创建时间')
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')