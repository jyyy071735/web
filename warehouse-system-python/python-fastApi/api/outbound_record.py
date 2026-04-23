from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy import and_, or_
from sqlalchemy.orm import Session
from core.deps import get_current_admin, get_db
from core.response import ResponseModel
from core.exceptions import CustomException
from models.outbound_record import OutboundRecord
from models.product import Product
from models.customer import Customer
from schemas.outbound_record import (
    OutboundRecordCreate,
    OutboundRecordUpdate,
    OutboundRecordResponse,
    OutboundRecordQuery
)
import random
import string

router = APIRouter()

def generate_outbound_code():
    """生成出库编号：CK + 年月日 + 6位随机数"""
    date_str = datetime.now().strftime("%Y%m%d")
    random_str = ''.join(random.choices(string.digits, k=6))
    return f"CK{date_str}{random_str}"

@router.get("/list")
async def get_outbound_record_list(
    query: OutboundRecordQuery = Depends(),
    page: int = Query(1, description="页码", ge=1),
    page_size: int = Query(10, description="每页数量", ge=1, le=100),
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    """获取出库记录列表"""
    # 构建查询条件
    conditions = [OutboundRecord.is_deleted == 0]
    
    if query.outbound_code:
        conditions.append(OutboundRecord.outbound_code.like(f"%{query.outbound_code}%"))
    if query.product_id and query.product_id.strip():
        try:
            product_id = int(query.product_id)
            conditions.append(OutboundRecord.product_id == product_id)
        except ValueError:
            pass
    if query.customer_id and query.customer_id.strip():
        try:
            customer_id = int(query.customer_id)
            conditions.append(OutboundRecord.customer_id == customer_id)
        except ValueError:
            pass
    if query.warehouse_id and query.warehouse_id.strip():
        try:
            warehouse_id = int(query.warehouse_id)
            conditions.append(OutboundRecord.warehouse_id == warehouse_id)
        except ValueError:
            pass
    if query.location_id and query.location_id.strip():
        try:
            location_id = int(query.location_id)
            conditions.append(OutboundRecord.location_id == location_id)
        except ValueError:
            pass
    if query.status and query.status.strip():
        try:
            status = int(query.status)
            conditions.append(OutboundRecord.status == status)
        except ValueError:
            pass
    if query.start_time and query.end_time:
        try:
            start_datetime = datetime.strptime(query.start_time, "%Y-%m-%d")
            end_datetime = datetime.strptime(query.end_time, "%Y-%m-%d")
            # 设置结束时间为当天的23:59:59
            end_datetime = end_datetime.replace(hour=23, minute=59, second=59)
            conditions.append(OutboundRecord.outbound_time.between(start_datetime, end_datetime))
        except ValueError:
            pass
    elif query.start_time:
        try:
            start_datetime = datetime.strptime(query.start_time, "%Y-%m-%d")
            conditions.append(OutboundRecord.outbound_time >= start_datetime)
        except ValueError:
            pass
    elif query.end_time:
        try:
            end_datetime = datetime.strptime(query.end_time, "%Y-%m-%d")
            end_datetime = end_datetime.replace(hour=23, minute=59, second=59)
            conditions.append(OutboundRecord.outbound_time <= end_datetime)
        except ValueError:
            pass

    # 查询总数
    total = db.query(OutboundRecord).filter(and_(*conditions)).count()
    
    # 分页查询数据，关联产品和客户信息
    items = db.query(OutboundRecord, Product.product_name, Customer.customer_name) \
        .join(Product, OutboundRecord.product_id == Product.id) \
        .join(Customer, OutboundRecord.customer_id == Customer.id) \
        .filter(and_(*conditions)) \
        .order_by(OutboundRecord.id.desc()) \
        .offset((page - 1) * page_size) \
        .limit(page_size) \
        .all()

    # 格式化返回数据
    formatted_items = []
    for item in items:
        record = item[0].__dict__
        record['product_name'] = item[1]
        record['customer_name'] = item[2]
        if record.get('outbound_time'):
            record['outbound_time'] = record['outbound_time'].strftime("%Y-%m-%d %H:%M:%S")
        formatted_items.append(record)

    return ResponseModel.success(data={
        "items": formatted_items,
        "total": total,
        "page": page,
        "page_size": page_size
    })

@router.post("/create")
async def create_outbound_record(
    record: OutboundRecordCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    """创建出库记录"""
    # 检查产品是否存在
    product = db.query(Product).filter(
        Product.id == record.product_id,
        Product.is_deleted == 0
    ).first()
    if not product:
        raise CustomException(msg="产品不存在")

    # 检查库存是否充足
    if product.stock_quantity < record.outbound_quantity:
        raise CustomException(msg="产品库存不足")

    # 创建出库记录
    new_record = OutboundRecord(
        outbound_code=generate_outbound_code(),
        product_id=record.product_id,
        customer_id=record.customer_id,
        outbound_quantity=record.outbound_quantity,
        remarks=record.remarks,
        outbound_time=record.outbound_time or datetime.now(),
        outbound_person=record.outbound_person,
        outbound_person_contact=record.outbound_person_contact,
        status=record.status,
        customer_receiver=record.customer_receiver,
        customer_receiver_phone=record.customer_receiver_phone,
        warehouse_id=record.warehouse_id,
        location_id=record.location_id,
        created_id=current_admin.id
    )
    db.add(new_record)

    # 更新产品库存
    product.stock_quantity -= record.outbound_quantity
    product.updated_id = current_admin.id

    try:
        db.commit()
        db.refresh(new_record)
        return ResponseModel.success(data=new_record)
    except Exception as e:
        db.rollback()
        raise CustomException(msg="创建出库记录失败")

@router.get("/detail/{record_id}")
async def get_outbound_record_detail(
    record_id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    """获取出库记录详情"""
    record = db.query(OutboundRecord).filter(
        OutboundRecord.id == record_id,
        OutboundRecord.is_deleted == 0
    ).first()
    
    if not record:
        raise CustomException(msg="出库记录不存在")
    
    return ResponseModel.success(data=record)

@router.put("/update/{record_id}")
async def update_outbound_record(
    record_id: int,
    record_update: OutboundRecordUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    """更新出库记录状态（弃用）"""
    # 查询出库记录
    record = db.query(OutboundRecord).filter(
        OutboundRecord.id == record_id,
        OutboundRecord.is_deleted == 0
    ).first()
    
    if not record:
        raise CustomException(msg="出库记录不存在")

    # 如果是弃用操作，需要恢复产品库存
    if record_update.status == 2 and record.status != 2:
        product = db.query(Product).filter(
            Product.id == record.product_id,
            Product.is_deleted == 0
        ).first()
        if product:
            product.stock_quantity += record.outbound_quantity
            product.updated_id = current_admin.id

    # 更新记录
    for key, value in record_update.model_dump(exclude_unset=True).items():
        setattr(record, key, value)
    record.updated_id = current_admin.id
    record.updated_time = datetime.now()

    try:
        db.commit()
        db.refresh(record)
        return ResponseModel.success(data=record)
    except Exception as e:
        db.rollback()
        raise CustomException(msg="更新出库记录失败")