import request from '@/utils/request'

// 产品管理相关接口

/**
 * 获取产品列表
 * @param {Object} params 查询参数
 * @returns {Promise}
 */
export function getProductList(params) {
  return request({
    url: '/product/list',
    method: 'get',
    params
  })
}

/**
 * 获取产品详情
 * @param {Number} id 产品ID
 * @returns {Promise}
 */
export function getProductDetail(id) {
  return request({
    url: `/product/detail/${id}`,
    method: 'get'
  })
}

/**
 * 创建产品
 * @param {Object} data 产品信息
 * @returns {Promise}
 */
export function createProduct(data) {
  return request({
    url: '/product/create',
    method: 'post',
    data
  })
}

/**
 * 更新产品
 * @param {Number} id 产品ID
 * @param {Object} data 更新信息
 * @returns {Promise}
 */
export function updateProduct(id, data) {
  return request({
    url: `/product/update/${id}`,
    method: 'put',
    data
  })
}

/**
 * 删除产品
 * @param {Number} id 产品ID
 * @returns {Promise}
 */
export function deleteProduct(id) {
  return request({
    url: `/product/delete/${id}`,
    method: 'delete'
  })
}

/**
 * 获取产品分类下拉列表
 * @returns {Promise}
 */
export function getProductCategoryOptions() {
  return request({
    url: '/product/category-options',
    method: 'get'
  })
}