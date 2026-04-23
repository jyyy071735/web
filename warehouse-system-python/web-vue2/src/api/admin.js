import request from '@/utils/request'

// 管理员相关接口

/**
 * 管理员登录
 * @param {Object} data 登录信息
 * @returns {Promise}
 */
export function login(data) {
  return request({
    url: '/admin/login',
    method: 'post',
    data
  })
}

/**
 * 获取管理员列表
 * @param {Object} params 查询参数
 * @returns {Promise}
 */
export function getAdminList(params) {
  return request({
    url: '/admin/list',
    method: 'get',
    params
  })
}

/**
 * 获取管理员详情
 * @param {Number} id 管理员ID
 * @returns {Promise}
 */
export function getAdminDetail(id) {
  return request({
    url: `/admin/detail/${id}`,
    method: 'get'
  })
}

/**
 * 创建管理员
 * @param {Object} data 管理员信息
 * @returns {Promise}
 */
export function createAdmin(data) {
  return request({
    url: '/admin/create',
    method: 'post',
    data
  })
}

/**
 * 更新管理员
 * @param {Number} id 管理员ID
 * @param {Object} data 更新信息
 * @returns {Promise}
 */
export function updateAdmin(id, data) {
  return request({
    url: `/admin/update/${id}`,
    method: 'put',
    data
  })
}

/**
 * 修改管理员密码
 * @param {Number} id 管理员ID
 * @param {Object} data 密码信息
 * @returns {Promise}
 */
export function changeAdminPassword(id, data) {
  return request({
    url: `/admin/change-password/${id}`,
    method: 'put',
    data
  })
}

/**
 * 删除管理员
 * @param {Number} id 管理员ID
 * @returns {Promise}
 */
export function deleteAdmin(id) {
  return request({
    url: `/admin/delete/${id}`,
    method: 'delete'
  })
}