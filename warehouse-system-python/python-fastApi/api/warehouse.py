from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from core.response import ResponseModel
from core.exceptions import CustomException
from core.deps import get_current_admin
from db.database import get_db
from models.admin import Admin
from models.warehouse import Warehouse
from schemas.warehouse import WarehouseCreate, WarehouseUpdate, WarehouseResponse, WarehouseSearchRequest

router = APIRouter()

@router.get("/list")
async def get_warehouse_list(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin),
    warehouse_name: Optional[str] = None
):
    """
    获取仓库列表（无分页，带搜索条件）
    """
    # 构建查询条件，只查询未删除的记录
    query = db.query(Warehouse).filter(Warehouse.is_deleted == 0)
    
    # 仓库名称搜索条件
    if warehouse_name:
        query = query.filter(Warehouse.warehouse_name.like(f"%{warehouse_name}%"))
    
    # 获取所有符合条件的仓库
    warehouses = query.all()
    
    # 转换为响应格式
    items = [WarehouseResponse.model_validate(warehouse) for warehouse in warehouses]
    
    return ResponseModel.success(
        data=items,
        msg="获取成功"
    )

@router.get("/detail/{warehouse_id}")
async def get_warehouse_detail(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取仓库详情
    """
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id,
        Warehouse.is_deleted == 0
    ).first()
    
    if not warehouse:
        raise CustomException(msg="仓库不存在")
    
    return ResponseModel.success(
        data=WarehouseResponse.model_validate(warehouse),
        msg="获取成功"
    )

@router.post("/create")
async def create_warehouse(
    warehouse_in: WarehouseCreate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    创建仓库
    """
    # 检查仓库编码是否已存在
    if db.query(Warehouse).filter(
        Warehouse.warehouse_code == warehouse_in.warehouse_code,
        Warehouse.is_deleted == 0
    ).first():
        raise CustomException(msg="仓库编码已存在")
    
    # 创建仓库对象
    warehouse = Warehouse(
        warehouse_code=warehouse_in.warehouse_code,
        warehouse_name=warehouse_in.warehouse_name,
        status=warehouse_in.status,
        remark=warehouse_in.remark,
        manager_name=warehouse_in.manager_name,
        manager_contact=warehouse_in.manager_contact,
        warehouse_address=warehouse_in.warehouse_address,
        created_id=current_admin.id,
        updated_id=current_admin.id
    )
    
    # 保存到数据库
    db.add(warehouse)
    db.commit()
    db.refresh(warehouse)
    
    return ResponseModel.success(
        data=WarehouseResponse.model_validate(warehouse),
        msg="创建成功"
    )

@router.put("/update/{warehouse_id}")
async def update_warehouse(
    warehouse_id: int,
    warehouse_in: WarehouseUpdate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    更新仓库信息
    """
    # 查找仓库
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id,
        Warehouse.is_deleted == 0
    ).first()
    
    if not warehouse:
        raise CustomException(msg="仓库不存在")
    
    # 如果更新仓库编码，检查是否重复
    if warehouse_in.warehouse_code and warehouse_in.warehouse_code != warehouse.warehouse_code:
        if db.query(Warehouse).filter(
            Warehouse.warehouse_code == warehouse_in.warehouse_code,
            Warehouse.is_deleted == 0,
            Warehouse.id != warehouse_id
        ).first():
            raise CustomException(msg="仓库编码已存在")
    
    # 更新字段
    update_data = warehouse_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(warehouse, field, value)
    
    # 更新操作者ID
    warehouse.updated_id = current_admin.id
    
    # 保存到数据库
    db.commit()
    db.refresh(warehouse)
    
    return ResponseModel.success(
        data=WarehouseResponse.model_validate(warehouse),
        msg="更新成功"
    )

@router.delete("/delete/{warehouse_id}")
async def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    删除仓库（如果有库位不允许删除）
    """
    # 查找仓库
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id,
        Warehouse.is_deleted == 0
    ).first()
    
    if not warehouse:
        raise CustomException(msg="仓库不存在")
    
    # 检查是否有关联的库位（需要先导入库位模型）
    from models.warehouse_position import WarehousePosition
    position_count = db.query(WarehousePosition).filter(
        WarehousePosition.warehouse_id == warehouse_id,
        WarehousePosition.is_deleted == 0
    ).count()
    
    if position_count > 0:
        raise CustomException(msg="该仓库下还有库位，不允许删除")
    
    # 软删除仓库
    warehouse.is_deleted = 1
    warehouse.updated_id = current_admin.id
    
    # 保存到数据库
    db.commit()
    
    return ResponseModel.success(
        msg="删除成功"
    )