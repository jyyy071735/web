from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from core.response import ResponseModel
from core.exceptions import CustomException
from core.deps import get_current_admin
from db.database import get_db
from models.admin import Admin
from models.warehouse import Warehouse
from models.warehouse_position import WarehousePosition
from schemas.warehouse_position import (
    WarehousePositionCreate, 
    WarehousePositionUpdate, 
    WarehousePositionResponse, 
    WarehousePositionListResponse
)

router = APIRouter()

@router.get("/list")
async def get_warehouse_position_list(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    warehouse_id: Optional[int] = None,
    position_name: Optional[str] = None
):
    """
    获取库位列表（分页）
    """
    # 构建查询条件，只查询未删除的记录
    query = db.query(WarehousePosition).filter(WarehousePosition.is_deleted == 0)
    
    # 仓库ID筛选条件
    if warehouse_id:
        query = query.filter(WarehousePosition.warehouse_id == warehouse_id)
    
    # 库位名称搜索条件
    if position_name:
        query = query.filter(WarehousePosition.position_name.like(f"%{position_name}%"))
    
    # 获取总数
    total = query.count()
    
    # 分页查询
    positions = query.offset((page - 1) * page_size).limit(page_size).all()
    
    # 转换为响应格式
    items = [WarehousePositionResponse.model_validate(position) for position in positions]
    
    response = WarehousePositionListResponse(
        total=total,
        items=items,
        page=page,
        page_size=page_size
    )
    
    return ResponseModel.success(
        data=response.model_dump(),
        msg="获取成功"
    )

@router.get("/detail/{position_id}")
async def get_warehouse_position_detail(
    position_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取库位详情
    """
    position = db.query(WarehousePosition).filter(
        WarehousePosition.id == position_id,
        WarehousePosition.is_deleted == 0
    ).first()
    
    if not position:
        raise CustomException(msg="库位不存在")
    
    return ResponseModel.success(
        data=WarehousePositionResponse.model_validate(position),
        msg="获取成功"
    )

@router.post("/create")
async def create_warehouse_position(
    position_in: WarehousePositionCreate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    创建库位
    """
    # 检查仓库是否存在
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == position_in.warehouse_id,
        Warehouse.is_deleted == 0
    ).first()
    
    if not warehouse:
        raise CustomException(msg="仓库不存在")
    
    # 检查库位编码是否已存在（如果提供了编码）
    if position_in.position_code:
        if db.query(WarehousePosition).filter(
            WarehousePosition.position_code == position_in.position_code,
            WarehousePosition.is_deleted == 0
        ).first():
            raise CustomException(msg="库位编码已存在")
    
    # 创建库位对象
    position = WarehousePosition(
        position_name=position_in.position_name,
        position_code=position_in.position_code,
        status=position_in.status,
        remark=position_in.remark,
        warehouse_id=position_in.warehouse_id,
        created_id=current_admin.id,
        updated_id=current_admin.id
    )
    
    # 保存到数据库
    db.add(position)
    db.commit()
    db.refresh(position)
    
    return ResponseModel.success(
        data=WarehousePositionResponse.model_validate(position),
        msg="创建成功"
    )

@router.put("/update/{position_id}")
async def update_warehouse_position(
    position_id: int,
    position_in: WarehousePositionUpdate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    更新库位信息
    """
    # 查找库位
    position = db.query(WarehousePosition).filter(
        WarehousePosition.id == position_id,
        WarehousePosition.is_deleted == 0
    ).first()
    
    if not position:
        raise CustomException(msg="库位不存在")
    
    # 如果更新仓库ID，检查仓库是否存在
    if position_in.warehouse_id and position_in.warehouse_id != position.warehouse_id:
        warehouse = db.query(Warehouse).filter(
            Warehouse.id == position_in.warehouse_id,
            Warehouse.is_deleted == 0
        ).first()
        
        if not warehouse:
            raise CustomException(msg="仓库不存在")
    
    # 如果更新库位编码，检查是否重复
    if position_in.position_code and position_in.position_code != position.position_code:
        if db.query(WarehousePosition).filter(
            WarehousePosition.position_code == position_in.position_code,
            WarehousePosition.is_deleted == 0,
            WarehousePosition.id != position_id
        ).first():
            raise CustomException(msg="库位编码已存在")
    
    # 更新字段
    update_data = position_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(position, field, value)
    
    # 更新操作者ID
    position.updated_id = current_admin.id
    
    # 保存到数据库
    db.commit()
    db.refresh(position)
    
    return ResponseModel.success(
        data=WarehousePositionResponse.model_validate(position),
        msg="更新成功"
    )

@router.delete("/delete/{position_id}")
async def delete_warehouse_position(
    position_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    删除库位
    """
    # 查找库位
    position = db.query(WarehousePosition).filter(
        WarehousePosition.id == position_id,
        WarehousePosition.is_deleted == 0
    ).first()
    
    if not position:
        raise CustomException(msg="库位不存在")
    
    # 软删除库位
    position.is_deleted = 1
    position.updated_id = current_admin.id
    
    # 保存到数据库
    db.commit()
    
    return ResponseModel.success(
        msg="删除成功"
    )