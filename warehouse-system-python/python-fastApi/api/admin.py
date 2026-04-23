from datetime import timedelta
from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from core.config import settings
from core.security import create_access_token
from core.response import ResponseModel
from core.exceptions import CustomException
from core.deps import get_current_admin
from db.database import get_db
from models.admin import Admin
from schemas.admin import AdminLogin, Token, AdminResponse, AdminCreate, AdminUpdate, AdminListResponse
import hashlib

router = APIRouter()

@router.post("/login")
async def login(login_data: AdminLogin, db: Session = Depends(get_db)):
    # 查询管理员
    admin = db.query(Admin).filter(Admin.username == login_data.username).first()
    if not admin:
        raise CustomException(msg="用户名或密码错误")
    
    # MD5加密密码进行比对
    md5_password = hashlib.md5(login_data.password.encode()).hexdigest()
    if admin.password != md5_password:
        raise CustomException(msg="用户名或密码错误")
    
    # 生成访问令牌
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(admin.id)},
        expires_delta=access_token_expires
    )
    
    token = Token(
        access_token=access_token,
        token_type="bearer"
    )
    
    return ResponseModel.success(
        data=token.model_dump(),
        msg="登录成功"
    )

@router.get("/info")
async def get_admin_info(admin: Admin = Depends(get_current_admin)):
    return ResponseModel.success(
        data=AdminResponse.model_validate(admin),
        msg="获取成功"
    )

@router.get("/list")
async def get_admin_list(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    username: Optional[str] = None
):
    query = db.query(Admin)
    if username:
        query = query.filter(Admin.username.like(f"%{username}%"))
    
    total = query.count()
    items = [AdminResponse.model_validate(item) for item in query.offset((page - 1) * page_size).limit(page_size).all()]
    
    response = AdminListResponse(total=total, items=items)
    return ResponseModel.success(data=response.model_dump())

@router.get("/detail/{admin_id}")
async def get_admin_detail(
    admin_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise CustomException(msg="管理员不存在")
    return ResponseModel.success(data=AdminResponse.model_validate(admin))

@router.post("/create")
async def create_admin(
    admin_in: AdminCreate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    # 检查用户名是否已存在
    if db.query(Admin).filter(Admin.username == admin_in.username).first():
        raise CustomException(msg="用户名已存在")
    
    # MD5加密密码
    md5_password = hashlib.md5(admin_in.password.encode()).hexdigest()
    # 系统添加的账号都是普通管理员，写死is_super=False
    admin = Admin(
        username=admin_in.username,
        password=md5_password,
        nickname=admin_in.nickname,
        is_super=False  # 写死为普通管理员
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    return ResponseModel.success(data=AdminResponse.model_validate(admin))

@router.put("/update/{admin_id}")
async def update_admin(
    admin_id: int,
    admin_in: AdminUpdate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise CustomException(msg="管理员不存在")
    
    update_data = admin_in.model_dump()
    admin.nickname = update_data['nickname']
    
    db.commit()
    db.refresh(admin)
    return ResponseModel.success(data=AdminResponse.model_validate(admin))

@router.put("/change-password/{admin_id}")
async def change_admin_password(
    admin_id: int,
    password_data: dict,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    修改管理员密码
    """
    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise CustomException(msg="管理员不存在")
    
    # MD5加密新密码
    new_password = password_data.get("password")
    if not new_password:
        raise CustomException(msg="新密码不能为空")
    
    md5_password = hashlib.md5(new_password.encode()).hexdigest()
    admin.password = md5_password
    
    db.commit()
    db.refresh(admin)
    return ResponseModel.success(msg="密码修改成功")

@router.delete("/delete/{admin_id}")
async def delete_admin(
    admin_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise CustomException(msg="管理员不存在")
    
    # 不允许删除超级管理员
    if admin.is_super:
        raise CustomException(msg="不能删除超级管理员")
    
    db.delete(admin)
    db.commit()
    return ResponseModel.success()