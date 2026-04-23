#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2024/3/25 14:30
# @Author  : Json
# @Email   : json.code@email.com
# @File    : dashboard.py

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class StockOverview(BaseModel):
    """库存总览数据模型"""
    total_products: int  # 总产品数
    total_stock: float  # 总库存量
    total_inbound: float  # 总入库量
    total_outbound: float  # 总出库量

class TrendData(BaseModel):
    """趋势数据点模型"""
    date: str  # 日期
    inbound: float  # 入库数量
    outbound: float  # 出库数量

class CategoryStock(BaseModel):
    """分类库存数据模型"""
    category_name: str  # 分类名称
    stock_quantity: int  # 库存数量
    percentage: float  # 占比

class DashboardData(BaseModel):
    """仪表板完整数据模型"""
    overview: StockOverview  # 库存总览
    trend: List[TrendData]  # 入库出库趋势
    category_stock: List[CategoryStock]  # 分类库存占比