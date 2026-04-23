#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2024/3/25 14:30
# @Author  : Json
# @Email   : json.code@email.com
# @File    : dashboard.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, text
from datetime import datetime, timedelta
from typing import List

from core.deps import get_db
from core.response import ResponseModel
from schemas.dashboard import DashboardData, StockOverview, TrendData, CategoryStock
from models.product import Product
from models.product_category import ProductCategory
from models.inbound_record import InboundRecord
from models.outbound_record import OutboundRecord

router = APIRouter()

@router.get("/data")
async def get_dashboard_data(db: Session = Depends(get_db)):
    """获取仪表板数据"""
    try:
        # 1. 获取库存总览数据
        overview = get_stock_overview(db)
        
        # 2. 获取入库出库趋势数据
        trend = get_inout_trend(db)
        
        # 3. 获取分类库存占比数据
        category_stock = get_category_stock(db)
        
        # 使用统一响应格式返回数据
        return ResponseModel.success(
            data={
                "overview": overview,
                "trend": trend,
                "category_stock": category_stock
            },
            msg="获取仪表板数据成功"
        )
    except Exception as e:
        return ResponseModel.error(msg=f"获取仪表板数据失败: {str(e)}")

def get_stock_overview(db: Session) -> StockOverview:
    """获取库存总览数据"""
    # 查询总产品数
    total_products = db.query(func.count(Product.id)).filter(Product.is_deleted == 0).scalar() or 0
    
    # 查询总库存量
    total_stock = db.query(func.sum(Product.stock_quantity)).filter(Product.is_deleted == 0).scalar() or 0
    
    # 查询总入库量
    total_inbound = db.query(func.sum(InboundRecord.inbound_quantity))\
        .filter(InboundRecord.is_deleted == 0, InboundRecord.status == 1).scalar() or 0
    
    # 查询总出库量
    total_outbound = db.query(func.sum(OutboundRecord.outbound_quantity))\
        .filter(OutboundRecord.is_deleted == 0, OutboundRecord.status == 1).scalar() or 0
    
    return {
        "total_products": total_products,
        "total_stock": total_stock,
        "total_inbound": total_inbound,
        "total_outbound": total_outbound
    }

def get_inout_trend(db: Session) -> List[TrendData]:
    """获取最近7天的入库出库趋势数据"""
    # 计算日期范围
    end_date = datetime.now()
    start_date = end_date - timedelta(days=6)
    
    # 生成日期列表
    date_list = []
    current_date = start_date
    while current_date <= end_date:
        date_list.append(current_date.strftime("%Y-%m-%d"))
        current_date += timedelta(days=1)
    
    # 查询入库数据
    inbound_data = db.query(
        func.date(InboundRecord.inbound_time).label('date'),
        func.sum(InboundRecord.inbound_quantity).label('quantity')
    ).filter(
        InboundRecord.is_deleted == 0,
        InboundRecord.status == 1,
        InboundRecord.inbound_time >= start_date,
        InboundRecord.inbound_time <= end_date
    ).group_by(text('date')).all()
    
    # 查询出库数据
    outbound_data = db.query(
        func.date(OutboundRecord.outbound_time).label('date'),
        func.sum(OutboundRecord.outbound_quantity).label('quantity')
    ).filter(
        OutboundRecord.is_deleted == 0,
        OutboundRecord.status == 1,
        OutboundRecord.outbound_time >= start_date,
        OutboundRecord.outbound_time <= end_date
    ).group_by(text('date')).all()
    
    # 转换为字典方便查找
    inbound_dict = {str(x.date): x.quantity for x in inbound_data}
    outbound_dict = {str(x.date): x.quantity for x in outbound_data}
    
    # 组装数据
    trend_data = []
    for date in date_list:
        trend_data.append({
            "date": date,
            "inbound": inbound_dict.get(date, 0),
            "outbound": outbound_dict.get(date, 0)
        })
    
    return trend_data

def get_category_stock(db: Session) -> List[CategoryStock]:
    """获取分类库存占比数据"""
    # 查询各分类的库存数量
    category_stocks = db.query(
        ProductCategory.category_name,
        func.sum(Product.stock_quantity).label('stock_quantity')
    ).join(
        Product, Product.category_id == ProductCategory.id
    ).filter(
        ProductCategory.is_deleted == 0,
        Product.is_deleted == 0
    ).group_by(
        ProductCategory.id,
        ProductCategory.category_name
    ).all()
    
    # 计算总库存量
    total_stock = sum(stock.stock_quantity for stock in category_stocks)
    
    # 计算各分类占比
    result = []
    for stock in category_stocks:
        percentage = round(stock.stock_quantity / total_stock * 100, 2) if total_stock > 0 else 0
        result.append({
            "category_name": stock.category_name,
            "stock_quantity": stock.stock_quantity,
            "percentage": percentage
        })
    
    return result