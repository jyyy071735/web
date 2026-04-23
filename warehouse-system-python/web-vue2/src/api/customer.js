import request from '@/utils/request'

// 客户管理相关接口

/**
 * 获取客户列表
 * @param {Object} params 查询参数
 * @returns {Promise}
 */
export function getCustomerList(params) {
  return request({
    url: '/customer/list',
    method: 'get',
    params
  })
}

/**
 * 获取客户详情
 * @param {Number} id 客户ID
 * @returns {Promise}
 */
export function getCustomerDetail(id) {
  return request({
    url: `/customer/${id}`,
    method: 'get'
  })
}

/**
 * 创建客户
 * @param {Object} data 客户信息
 * @returns {Promise}
 */
export function createCustomer(data) {
  return request({
    url: '/customer/create',
    method: 'post',
    data
  })
}

/**
 * 更新客户信息
 * @param {Number} id 客户ID
 * @param {Object} data 客户信息
 * @returns {Promise}
 */
export function updateCustomer(id, data) {
  return request({
    url: `/customer/${id}`,
    method: 'put',
    data
  })
}

/**
 * 删除客户
 * @param {Number} id 客户ID
 * @returns {Promise}
 */
export function deleteCustomer(id) {
  return request({
    url: `/customer/${id}`,
    method: 'delete'
  })
}