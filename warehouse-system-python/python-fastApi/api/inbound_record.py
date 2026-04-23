from typing import Optional, Union
from datetime import datetime
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, func
from core.response import ResponseModel
from core.exceptions import CustomException
from core.deps import get_current_admin
from db.database import get_db
from models.admin import Admin
from models.inbound_record import InboundRecord
from models.product import Product
from models.supplier import Supplier
from models.warehouse import Warehouse
from models.warehouse_position import WarehousePosition
from schemas.inbound_record import (
    InboundRecordCreate, InboundRecordUpdate, InboundRecordResponse,
    InboundRecordSearchRequest, DropdownOptions, WarehousePositionOption
)

router = APIRouter()

@router.get("/list")
async def get_inbound_record_list(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    inbound_code: Optional[str] = None,
    product_name: Optional[str] = None,
    supplier_name: Optional[str] = None,
    warehouse_name: Optional[str] = None,
    inbound_person: Optional[str] = None,
    status: Union[int, str, None] = None,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None
):
    """
    获取入库记录列表（分页，带搜索条件）
    """
    # 构建查询条件，只查询未删除的记录
    query = db.query(
        InboundRecord,
        Product.product_name,
        Supplier.supplier_name,
        Warehouse.warehouse_name,
        WarehousePosition.position_name
    ).join(
        Product, InboundRecord.product_id == Product.id
    ).join(
        Supplier, InboundRecord.supplier_id == Supplier.id
    ).join(
        Warehouse, InboundRecord.warehouse_id == Warehouse.id
    ).join(
        WarehousePosition, InboundRecord.location_id == WarehousePosition.id
    ).filter(InboundRecord.is_deleted == 0)
    
    # 入库编号搜索条件
    if inbound_code:
        query = query.filter(InboundRecord.inbound_code.like(f"%{inbound_code}%"))
    
    # 产品名称搜索条件
    if product_name:
        query = query.filter(Product.product_name.like(f"%{product_name}%"))
    
    # 供应商名称搜索条件
    if supplier_name:
        query = query.filter(Supplier.supplier_name.like(f"%{supplier_name}%"))
    
    # 仓库名称搜索条件
    if warehouse_name:
        query = query.filter(Warehouse.warehouse_name.like(f"%{warehouse_name}%"))
    
    # 入库人搜索条件
    if inbound_person:
        query = query.filter(InboundRecord.inbound_person.like(f"%{inbound_person}%"))
    
    # 状态搜索条件
    if status is not None and status != "":
        try:
            status_int = int(status)
            query = query.filter(InboundRecord.status == status_int)
        except (ValueError, TypeError):
            pass
    
    # 时间范围搜索条件
    if start_time:
        try:
            start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
            query = query.filter(InboundRecord.inbound_time >= start_datetime)
        except ValueError:
            pass
    
    if end_time:
        try:
            end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
            query = query.filter(InboundRecord.inbound_time <= end_datetime)
        except ValueError:
            pass
    
    # 按创建时间倒序排序
    query = query.order_by(InboundRecord.created_time.desc())
    
    # 分页查询
    total = query.count()
    records = query.offset((page - 1) * size).limit(size).all()
    
    # 组装响应数据
    result_items = []
    for record, product_name, supplier_name, warehouse_name, position_name in records:
        record_dict = InboundRecordResponse.model_validate(record).model_dump()
        record_dict['product_name'] = product_name
        record_dict['supplier_name'] = supplier_name
        record_dict['warehouse_name'] = warehouse_name
        record_dict['location_name'] = position_name
        result_items.append(record_dict)
    
    return ResponseModel.success(
        data={
            "items": result_items,
            "total": total,
            "page": page,
            "size": size
        },
        msg="获取入库记录列表成功"
    )

@router.get("/detail/{record_id}")
async def get_inbound_record_detail(
    record_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取入库记录详情
    """
    # 查询入库记录及关联信息
    record_data = db.query(
        InboundRecord,
        Product.product_name,
        Supplier.supplier_name,
        Warehouse.warehouse_name,
        WarehousePosition.position_name
    ).join(
        Product, InboundRecord.product_id == Product.id
    ).join(
        Supplier, InboundRecord.supplier_id == Supplier.id
    ).join(
        Warehouse, InboundRecord.warehouse_id == Warehouse.id
    ).join(
        WarehousePosition, InboundRecord.location_id == WarehousePosition.id
    ).filter(
        InboundRecord.id == record_id,
        InboundRecord.is_deleted == 0
    ).first()
    
    if not record_data:
        raise CustomException(msg="入库记录不存在", code=404)
    
    record, product_name, supplier_name, warehouse_name, position_name = record_data
    
    # 组装响应数据
    record_dict = InboundRecordResponse.model_validate(record).model_dump()
    record_dict['product_name'] = product_name
    record_dict['supplier_name'] = supplier_name
    record_dict['warehouse_name'] = warehouse_name
    record_dict['location_name'] = position_name
    
    return ResponseModel.success(
        data=record_dict,
        msg="获取入库记录详情成功"
    )

@router.post("/create")
async def create_inbound_record(
    record_in: InboundRecordCreate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    创建入库记录
    """
    # 验证产品是否存在
    product = db.query(Product).filter(
        Product.id == record_in.product_id,
        Product.is_deleted == 0
    ).first()
    if not product:
        raise CustomException(msg="产品不存在", code=400)
    
    # 验证供应商是否存在
    supplier = db.query(Supplier).filter(
        Supplier.id == record_in.supplier_id,
        Supplier.is_deleted == 0
    ).first()
    if not supplier:
        raise CustomException(msg="供应商不存在", code=400)
    
    # 验证仓库是否存在
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == record_in.warehouse_id,
        Warehouse.is_deleted == 0
    ).first()
    if not warehouse:
        raise CustomException(msg="仓库不存在", code=400)
    
    # 验证库位是否存在且属于指定仓库
    position = db.query(WarehousePosition).filter(
        WarehousePosition.id == record_in.location_id,
        WarehousePosition.warehouse_id == record_in.warehouse_id,
        WarehousePosition.is_deleted == 0
    ).first()
    if not position:
        raise CustomException(msg="库位不存在或不属于指定仓库", code=400)
    
    # 生成入库编号
    today = datetime.now().strftime("%Y%m%d")
    count = db.query(func.count(InboundRecord.id)).filter(
        InboundRecord.inbound_code.like(f"IN{today}%")
    ).scalar()
    inbound_code = f"IN{today}{str(count + 1).zfill(4)}"
    
    # 创建入库记录
    db_record = InboundRecord(
        inbound_code=inbound_code,
        product_id=record_in.product_id,
        supplier_id=record_in.supplier_id,
        warehouse_id=record_in.warehouse_id,
        location_id=record_in.location_id,
        inbound_quantity=record_in.inbound_quantity,
        waste_quantity=record_in.waste_quantity,
        remarks=record_in.remarks,
        inbound_time=record_in.inbound_time or datetime.now(),
        inbound_person=record_in.inbound_person,
        inbound_person_contact=record_in.inbound_person_contact,
        status=record_in.status,
        created_id=current_admin.id,
        updated_id=current_admin.id
    )
    
    db.add(db_record)
    
    # 更新产品库存数量
    if record_in.inbound_quantity > 0:
        product.stock_quantity += record_in.inbound_quantity
        product.updated_id = current_admin.id
        product.updated_time = datetime.now()
    
    try:
        db.commit()
        db.refresh(db_record)
        return ResponseModel.success(
            data={"id": db_record.id, "inbound_code": db_record.inbound_code},
            msg="创建入库记录成功"
        )
    except Exception as e:
        db.rollback()
        raise CustomException(msg=f"创建入库记录失败: {str(e)}", code=500)

@router.put("/disable/{record_id}")
async def disable_inbound_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    弃用入库记录
    """
    # 查询入库记录
    record = db.query(InboundRecord).filter(
        InboundRecord.id == record_id,
        InboundRecord.is_deleted == 0
    ).first()
    
    if not record:
        raise CustomException(msg="入库记录不存在", code=404)
    
    if record.status == 2:
        raise CustomException(msg="入库记录已经是弃用状态", code=400)
    
    # 查询产品
    product = db.query(Product).filter(
        Product.id == record.product_id,
        Product.is_deleted == 0
    ).first()
    
    if not product:
        raise CustomException(msg="关联产品不存在", code=400)
    
    # 检查库存是否足够扣减
    if product.stock_quantity < record.inbound_quantity:
        raise CustomException(msg="产品库存不足，无法弃用该入库记录", code=400)
    
    # 更新入库记录状态为弃用
    record.status = 2
    record.updated_id = current_admin.id
    record.updated_time = datetime.now()
    
    # 从产品库存中扣减入库数量
    product.stock_quantity -= record.inbound_quantity
    product.updated_id = current_admin.id
    product.updated_time = datetime.now()
    
    try:
        db.commit()
        return ResponseModel.success(msg="弃用入库记录成功")
    except Exception as e:
        db.rollback()
        raise CustomException(msg=f"弃用入库记录失败: {str(e)}", code=500)

@router.get("/dropdown-options")
async def get_dropdown_options(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取下拉选项数据
    """
    # 获取产品选项
    products = db.query(Product).filter(
        Product.is_deleted == 0,
        Product.status == 1
    ).all()
    product_options = [{"id": p.id, "name": p.product_name, "code": p.product_code} for p in products]
    
    # 获取供应商选项
    suppliers = db.query(Supplier).filter(Supplier.is_deleted == 0).all()
    supplier_options = [{"id": s.id, "name": s.supplier_name} for s in suppliers]
    
    # 获取仓库选项
    warehouses = db.query(Warehouse).filter(
        Warehouse.is_deleted == 0,
        Warehouse.status == 1
    ).all()
    warehouse_options = [{"id": w.id, "name": w.warehouse_name, "code": w.warehouse_code} for w in warehouses]
    
    return ResponseModel.success(
        data={
            "products": product_options,
            "suppliers": supplier_options,
            "warehouses": warehouse_options
        },
        msg="获取下拉选项成功"
    )

@router.get("/positions/{warehouse_id}")
async def get_warehouse_positions(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    根据仓库ID获取库位选项
    """
    positions = db.query(WarehousePosition).filter(
        WarehousePosition.warehouse_id == warehouse_id,
        WarehousePosition.is_deleted == 0,
        WarehousePosition.status == 1
    ).all()
    
    position_options = [
        WarehousePositionOption(
            id=p.id,
            position_name=p.position_name,
            position_code=p.position_code
        ) for p in positions
    ]
    
    return ResponseModel.success(
        data=position_options,
        msg="获取库位选项成功"
    )