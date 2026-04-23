import request from '@/utils/request'

/**
 * 获取供应商列表
 * @param {Object} params - 查询参数
 * @param {number} params.page - 页码
 * @param {number} params.page_size - 每页数量
 * @param {string} params.supplier_name - 供应商名称筛选
 * @param {string} params.contact_person - 联系人筛选
 * @param {string} params.industry - 行业筛选
 */
export function getSupplierList(params) {
  return request({
    url: '/supplier/list',
    method: 'get',
    params
  })
}

/**
 * 获取供应商详情
 * @param {number} id - 供应商ID
 */
export function getSupplierDetail(id) {
  return request({
    url: `/supplier/detail/${id}`,
    method: 'get'
  })
}

/**
 * 创建供应商
 * @param {Object} data - 供应商数据
 * @param {string} data.supplier_name - 供应商名称
 * @param {string} data.supplier_short_name - 供应商简称
 * @param {string} data.contact_person - 联系人
 * @param {string} data.contact_phone - 联系电话
 * @param {string} data.address - 地址
 * @param {string} data.salesperson - 业务员
 * @param {string} data.salesperson_phone - 业务员联系电话
 * @param {string} data.industry - 行业
 * @param {string} data.remark - 备注
 */
export function createSupplier(data) {
  return request({
    url: '/supplier/create',
    method: 'post',
    data
  })
}

/**
 * 更新供应商
 * @param {number} id - 供应商ID
 * @param {Object} data - 更新的供应商数据
 */
export function updateSupplier(id, data) {
  return request({
    url: `/supplier/update/${id}`,
    method: 'put',
    data
  })
}

/**
 * 删除供应商
 * @param {number} id - 供应商ID
 */
export function deleteSupplier(id) {
  return request({
    url: `/supplier/delete/${id}`,
    method: 'delete'
  })
}