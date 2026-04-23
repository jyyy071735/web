from fastapi import APIRouter
from . import admin, warehouse, warehouse_position, product_category, product, customer, supplier, inbound_record, outbound_record, dashboard

api_router = APIRouter()

# 注册管理员路由
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])

# 注册仓库路由
api_router.include_router(warehouse.router, prefix="/warehouse", tags=["warehouse"])

# 注册仓库库位路由
api_router.include_router(warehouse_position.router, prefix="/warehouse_position", tags=["warehouse_position"])

# 注册产品分类路由
api_router.include_router(product_category.router, prefix="/product_category", tags=["product_category"])

# 注册产品路由
api_router.include_router(product.router, prefix="/product", tags=["product"])

# 注册客户路由
api_router.include_router(customer.router, prefix="/customer", tags=["customer"])

# 注册供应商路由
api_router.include_router(supplier.router, prefix="/supplier", tags=["supplier"])

# 注册入库记录路由
api_router.include_router(inbound_record.router, prefix="/inbound_record", tags=["inbound_record"])

# 注册出库记录路由
api_router.include_router(outbound_record.router, prefix="/outbound_record", tags=["outbound_record"])

# 注册仪表板路由
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
