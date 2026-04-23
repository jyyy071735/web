from typing import Optional, Union
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_
from core.response import ResponseModel
from core.exceptions import CustomException
from core.deps import get_current_admin
from db.database import get_db
from models.admin import Admin
from models.product import Product
from models.product_category import ProductCategory
from schemas.product import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter()

@router.get("/list")
async def get_product_list(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    product_name: Optional[str] = None,
    product_code: Optional[str] = None,
    category_id: Union[int, str, None] = None,
    brand: Optional[str] = None,
    status: Optional[int] = None
):
    """
    获取产品列表（分页，带搜索条件）
    """
    # 构建查询条件，只查询未删除的记录
    query = db.query(Product).filter(Product.is_deleted == 0)
    
    # 产品名称搜索条件
    if product_name:
        query = query.filter(Product.product_name.like(f"%{product_name}%"))
    
    # 产品编码搜索条件
    if product_code:
        query = query.filter(Product.product_code.like(f"%{product_code}%"))
    
    # 分类搜索条件
    if category_id is not None and category_id != "" and str(category_id).isdigit():
        query = query.filter(Product.category_id == int(category_id))
    
    # 品牌搜索条件
    if brand:
        query = query.filter(Product.brand.like(f"%{brand}%"))
    
    # 状态搜索条件
    if status is not None:
        query = query.filter(Product.status == status)
    
    # 按创建时间倒序排序
    query = query.order_by(Product.created_time.desc())
    
    # 分页查询
    total = query.count()
    products = query.offset((page - 1) * size).limit(size).all()
    
    # 获取分类信息并组装响应数据
    result_items = []
    for product in products:
        product_dict = ProductResponse.model_validate(product).model_dump()
        
        # 获取分类名称
        if product.category_id:
            category = db.query(ProductCategory).filter(
                ProductCategory.id == product.category_id,
                ProductCategory.is_deleted == 0
            ).first()
            if category:
                product_dict['category_name'] = category.category_name
        
        result_items.append(product_dict)
    
    return ResponseModel.success(
        data={
            "items": result_items,
            "total": total,
            "page": page,
            "page_size": size
        },
        msg="获取成功"
    )

@router.get("/detail/{product_id}")
async def get_product_detail(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取产品详情
    """
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_deleted == 0
    ).first()
    
    if not product:
        raise CustomException(msg="产品不存在")
    
    # 获取分类名称
    product_dict = ProductResponse.model_validate(product).model_dump()
    if product.category_id:
        category = db.query(ProductCategory).filter(
            ProductCategory.id == product.category_id,
            ProductCategory.is_deleted == 0
        ).first()
        if category:
            product_dict['category_name'] = category.category_name
    
    return ResponseModel.success(
        data=product_dict,
        msg="获取成功"
    )

@router.post("/create")
async def create_product(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    创建产品
    """
    # 检查产品编码是否已存在（如果提供了编码）
    if product_in.product_code:
        existing_product = db.query(Product).filter(
            Product.product_code == product_in.product_code,
            Product.is_deleted == 0
        ).first()
        
        if existing_product:
            raise CustomException(msg="产品编码已存在")
    
    # 检查分类是否存在（如果提供了分类ID）
    if product_in.category_id:
        category = db.query(ProductCategory).filter(
            ProductCategory.id == product_in.category_id,
            ProductCategory.is_deleted == 0
        ).first()
        
        if not category:
            raise CustomException(msg="产品分类不存在")
    
    # 创建新产品
    db_product = Product(
        product_code=product_in.product_code,
        product_name=product_in.product_name,
        category_id=product_in.category_id,
        short_name=product_in.short_name,
        model=product_in.model,
        brand=product_in.brand,
        stock_quantity=product_in.stock_quantity,
        purchase_price=product_in.purchase_price,
        sale_price=product_in.sale_price,
        status=product_in.status,
        unit=product_in.unit,
        remark=product_in.remark,
        created_id=current_admin.id,
        updated_id=current_admin.id
    )
    
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    # 获取分类名称
    product_dict = ProductResponse.model_validate(db_product).model_dump()
    if db_product.category_id:
        category = db.query(ProductCategory).filter(
            ProductCategory.id == db_product.category_id,
            ProductCategory.is_deleted == 0
        ).first()
        if category:
            product_dict['category_name'] = category.category_name
    
    return ResponseModel.success(
        data=product_dict,
        msg="创建成功"
    )

@router.put("/update/{product_id}")
async def update_product(
    product_id: int,
    product_in: ProductUpdate,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    更新产品
    """
    # 查找要更新的产品
    db_product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_deleted == 0
    ).first()
    
    if not db_product:
        raise CustomException(msg="产品不存在")
    
    # 如果要更新产品编码，检查是否与其他产品重复
    if product_in.product_code and product_in.product_code != db_product.product_code:
        existing_product = db.query(Product).filter(
            Product.product_code == product_in.product_code,
            Product.id != product_id,
            Product.is_deleted == 0
        ).first()
        
        if existing_product:
            raise CustomException(msg="产品编码已存在")
    
    # 检查分类是否存在（如果提供了分类ID）
    if product_in.category_id:
        category = db.query(ProductCategory).filter(
            ProductCategory.id == product_in.category_id,
            ProductCategory.is_deleted == 0
        ).first()
        
        if not category:
            raise CustomException(msg="产品分类不存在")
    
    # 更新字段
    update_data = product_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_product, field, value)
    
    # 更新操作者信息
    db_product.updated_id = current_admin.id
    
    db.commit()
    db.refresh(db_product)
    
    # 获取分类名称
    product_dict = ProductResponse.model_validate(db_product).model_dump()
    if db_product.category_id:
        category = db.query(ProductCategory).filter(
            ProductCategory.id == db_product.category_id,
            ProductCategory.is_deleted == 0
        ).first()
        if category:
            product_dict['category_name'] = category.category_name
    
    return ResponseModel.success(
        data=product_dict,
        msg="更新成功"
    )

@router.delete("/delete/{product_id}")
async def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    删除产品（软删除）
    """
    # 查找要删除的产品
    db_product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_deleted == 0
    ).first()
    
    if not db_product:
        raise CustomException(msg="产品不存在")
    
    # 软删除
    db_product.is_deleted = 1
    db_product.updated_id = current_admin.id
    
    db.commit()
    
    return ResponseModel.success(
        data=None,
        msg="删除成功"
    )

@router.get("/category-options")
async def get_product_categories(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """
    获取所有可用的产品分类（用于下拉选择）
    """
    categories = db.query(ProductCategory).filter(
        ProductCategory.is_deleted == 0,
        ProductCategory.status == 1
    ).order_by(ProductCategory.sort_order.asc()).all()
    
    category_list = []
    for category in categories:
        category_list.append({
            "value": category.id,
            "label": category.category_name
        })
    
    return ResponseModel.success(
        data=category_list,
        msg="获取成功"
    )