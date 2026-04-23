from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Union
from db.database import get_db
from core.response import ResponseModel
from models.customer import Customer
from schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from datetime import datetime

router = APIRouter()

@router.get("/list")
def get_customer_list(
    page: int = 1,
    page_size: int = 10,
    customer_name: Union[str, None] = None,
    contact_person: Union[str, None] = None,
    industry: Union[str, None] = None,
    db: Session = Depends(get_db)
):
    """
    获取客户分页列表
    
    Args:
        page: 页码
        page_size: 每页数量
        customer_name: 客户名称（模糊搜索）
        contact_person: 联系人（模糊搜索）
        industry: 行业（模糊搜索）
        db: 数据库会话
        
    Returns:
        dict: 分页客户列表数据
    """
    try:
        # 构建查询条件
        query = db.query(Customer).filter(Customer.is_deleted == 0)
        
        # 客户名称搜索条件
        if customer_name is not None and customer_name != "" and customer_name.strip():
            query = query.filter(Customer.customer_name.like(f"%{customer_name.strip()}%"))
        
        # 联系人搜索条件
        if contact_person is not None and contact_person != "" and contact_person.strip():
            query = query.filter(Customer.contact_person.like(f"%{contact_person.strip()}%"))
        
        # 行业搜索条件
        if industry is not None and industry != "" and industry.strip():
            query = query.filter(Customer.industry.like(f"%{industry.strip()}%"))
        
        # 按创建时间倒序排列
        query = query.order_by(Customer.created_time.desc())
        
        # 分页查询
        total = query.count()
        customers = query.offset((page - 1) * page_size).limit(page_size).all()
        
        return ResponseModel.success(
            data={
                "items": [CustomerResponse.model_validate(customer) for customer in customers],
                "total": total,
                "page": page,
                "page_size": page_size
            },
            msg="获取成功"
        )
    except Exception as e:
        return ResponseModel.error(msg=f"获取客户列表失败: {str(e)}")

@router.post("/create")
def create_customer(customer_data: CustomerCreate, db: Session = Depends(get_db)):
    """
    创建客户
    
    Args:
        customer_data: 客户创建数据
        db: 数据库会话
        
    Returns:
        dict: 创建结果
    """
    try:
        # 检查客户名称是否已存在
        existing_customer = db.query(Customer).filter(
            Customer.customer_name == customer_data.customer_name,
            Customer.is_deleted == 0
        ).first()
        
        if existing_customer:
            return ResponseModel.error(msg="客户名称已存在")
        
        # 创建新客户
        new_customer = Customer(
            customer_name=customer_data.customer_name,
            customer_short_name=customer_data.customer_short_name,
            contact_person=customer_data.contact_person,
            contact_phone=customer_data.contact_phone,
            address=customer_data.address,
            salesperson=customer_data.salesperson,
            salesperson_phone=customer_data.salesperson_phone,
            industry=customer_data.industry,
            remark=customer_data.remark,
            created_time=datetime.now(),
            updated_time=datetime.now()
        )
        
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)
        
        return ResponseModel.success(
            data=CustomerResponse.model_validate(new_customer),
            msg="客户创建成功"
        )
    except Exception as e:
        db.rollback()
        return ResponseModel.error(msg=f"创建客户失败: {str(e)}")

@router.get("/{customer_id}")
def get_customer_detail(customer_id: int, db: Session = Depends(get_db)):
    """
    获取客户详情
    
    Args:
        customer_id: 客户ID
        db: 数据库会话
        
    Returns:
        dict: 客户详情数据
    """
    try:
        customer = db.query(Customer).filter(
            Customer.id == customer_id,
            Customer.is_deleted == 0
        ).first()
        
        if not customer:
            return ResponseModel.error(msg="客户不存在")
        
        return ResponseModel.success(
            data=CustomerResponse.model_validate(customer),
            msg="获取成功"
        )
    except Exception as e:
        return ResponseModel.error(msg=f"获取客户详情失败: {str(e)}")

@router.put("/{customer_id}")
def update_customer(customer_id: int, customer_data: CustomerUpdate, db: Session = Depends(get_db)):
    """
    更新客户信息
    
    Args:
        customer_id: 客户ID
        customer_data: 客户更新数据
        db: 数据库会话
        
    Returns:
        dict: 更新结果
    """
    try:
        customer = db.query(Customer).filter(
            Customer.id == customer_id,
            Customer.is_deleted == 0
        ).first()
        
        if not customer:
            return ResponseModel.error(msg="客户不存在")
        
        # 如果更新客户名称，检查是否与其他客户重名
        if customer_data.customer_name and customer_data.customer_name != customer.customer_name:
            existing_customer = db.query(Customer).filter(
                Customer.customer_name == customer_data.customer_name,
                Customer.id != customer_id,
                Customer.is_deleted == 0
            ).first()
            
            if existing_customer:
                return ResponseModel.error(msg="客户名称已存在")
        
        # 更新客户信息
        update_data = customer_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(customer, field, value)
        
        customer.updated_time = datetime.now()
        
        db.commit()
        db.refresh(customer)
        
        return ResponseModel.success(
            data=CustomerResponse.model_validate(customer),
            msg="客户更新成功"
        )
    except Exception as e:
        db.rollback()
        return ResponseModel.error(msg=f"更新客户失败: {str(e)}")

@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    """
    删除客户（软删除）
    
    Args:
        customer_id: 客户ID
        db: 数据库会话
        
    Returns:
        dict: 删除结果
    """
    try:
        customer = db.query(Customer).filter(
            Customer.id == customer_id,
            Customer.is_deleted == 0
        ).first()
        
        if not customer:
            return ResponseModel.error(msg="客户不存在")
        
        # 软删除
        customer.is_deleted = 1
        customer.updated_time = datetime.now()
        
        db.commit()
        
        return ResponseModel.success(msg="客户删除成功")
    except Exception as e:
        db.rollback()
        return ResponseModel.error(msg=f"删除客户失败: {str(e)}")