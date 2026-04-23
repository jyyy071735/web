import request from '@/utils/request'

// 获取产品分类列表（分页）
export function getProductCategoryList(params) {
  return request({
    url: '/product_category/list',
    method: 'get',
    params
  })
}

// 获取产品分类详情
export function getProductCategoryDetail(id) {
  return request({
    url: `/product_category/detail/${id}`,
    method: 'get'
  })
}

// 创建产品分类
export function createProductCategory(data) {
  return request({
    url: '/product_category/create',
    method: 'post',
    data
  })
}

// 更新产品分类
export function updateProductCategory(id, data) {
  return request({
    url: `/product_category/update/${id}`,
    method: 'put',
    data
  })
}

// 删除产品分类
export function deleteProductCategory(id) {
  return request({
    url: `/product_category/delete/${id}`,
    method: 'delete'
  })
}