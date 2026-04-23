from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from core.response import ResponseModel
from core.exceptions import CustomException
from core.deps import get_current_admin
from db.database import get_db
from models.supplier import Supplier
from models.admin import Admin
from schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse
from datetime import datetime

router = APIRouter()

@router.get("/list")
async def get_supplier_list(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    supplier_name: Optional[str] = None,
    contact_person: Optional[str] = None,
    industry: Optional[str] = None
):
    """
    获取供应商列表（分页）
    """
    # 构建查询条件
    query = db.query(Supplier).filter(Supplier.is_deleted == False)
    
    if supplier_name:
        query = query.filter(Supplier.supplier_name.like(f"%{supplier_name}%"))
    if contact_person:
        query = query.filter(Supplier.contact_person.like(f"%{contact_person}%"))
    if industry:
        query = query.filter(Supplier.industry.like(f"%{industry}%"))
    
    # 分页查询
    total = query.count()
    suppliers = query.offset((page - 1) * page_size).limit(page_size).all()
    
    return ResponseModel.success(
        data={
            "items": [SupplierResponse.model_validate(supplier) for supplier in suppliers],
            "total": total,
            "page": page,
            "page_size": page_size
        },
        msg="获取成功"
    )

@router.get("/detail/{supplier_id}")
async def get_supplier_detail(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取供应商详情
    """
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_deleted == False
    ).first()
    
    if not supplier:
        raise CustomException(msg="供应商不存在")
    
    return ResponseModel.success(
        data=SupplierResponse.model_validate(supplier),
        msg="获取成功"
    )

@router.post("/create")
async def create_supplier(
    supplier_data: SupplierCreate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    创建供应商
    """
    # 检查供应商名称是否已存在
    existing_supplier = db.query(Supplier).filter(
        Supplier.supplier_name == supplier_data.supplier_name,
        Supplier.is_deleted == False
    ).first()
    
    if existing_supplier:
        raise CustomException(msg="供应商名称已存在")
    
    # 创建新供应商
    new_supplier = Supplier(
        supplier_name=supplier_data.supplier_name,
        supplier_short_name=supplier_data.supplier_short_name,
        contact_person=supplier_data.contact_person,
        contact_phone=supplier_data.contact_phone,
        address=supplier_data.address,
        salesperson=supplier_data.salesperson,
        salesperson_phone=supplier_data.salesperson_phone,
        industry=supplier_data.industry,
        remark=supplier_data.remark,
        created_id=current_admin.id,
        updated_id=current_admin.id
    )
    
    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)
    
    return ResponseModel.success(
        data=SupplierResponse.model_validate(new_supplier),
        msg="创建成功"
    )

@router.put("/update/{supplier_id}")
async def update_supplier(
    supplier_id: int,
    supplier_data: SupplierUpdate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    更新供应商
    """
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_deleted == False
    ).first()
    
    if not supplier:
        raise CustomException(msg="供应商不存在")
    
    # 如果更新供应商名称，检查是否与其他供应商重复
    if supplier_data.supplier_name and supplier_data.supplier_name != supplier.supplier_name:
        existing_supplier = db.query(Supplier).filter(
            Supplier.supplier_name == supplier_data.supplier_name,
            Supplier.id != supplier_id,
            Supplier.is_deleted == False
        ).first()
        
        if existing_supplier:
            raise CustomException(msg="供应商名称已存在")
    
    # 更新供应商信息
    update_data = supplier_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(supplier, field, value)
    
    supplier.updated_id = current_admin.id
    supplier.updated_time = datetime.now()
    
    db.commit()
    db.refresh(supplier)
    
    return ResponseModel.success(
        data=SupplierResponse.model_validate(supplier),
        msg="更新成功"
    )

@router.delete("/delete/{supplier_id}")
async def delete_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    删除供应商（软删除）
    """
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_deleted == False
    ).first()
    
    if not supplier:
        raise CustomException(msg="供应商不存在")
    
    # 软删除
    supplier.is_deleted = True
    supplier.updated_id = current_admin.id
    supplier.updated_time = datetime.now()
    
    db.commit()
    
    return ResponseModel.success(
        data=None,
        msg="删除成功"
    )