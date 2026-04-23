import request from '@/utils/request'

// 入库记录管理相关接口

/**
 * 获取入库记录列表
 * @param {Object} params 查询参数
 * @returns {Promise}
 */
export function getInboundRecordList(params) {
  return request({
    url: '/inbound_record/list',
    method: 'get',
    params
  })
}

/**
 * 获取入库记录详情
 * @param {Number} id 入库记录ID
 * @returns {Promise}
 */
export function getInboundRecordDetail(id) {
  return request({
    url: `/inbound_record/detail/${id}`,
    method: 'get'
  })
}

/**
 * 创建入库记录
 * @param {Object} data 入库记录信息
 * @returns {Promise}
 */
export function createInboundRecord(data) {
  return request({
    url: '/inbound_record/create',
    method: 'post',
    data
  })
}

/**
 * 弃用入库记录
 * @param {Number} id 入库记录ID
 * @returns {Promise}
 */
export function deprecateInboundRecord(id) {
  return request({
    url: `/inbound_record/disable/${id}`,
    method: 'put'
  })
}

/**
 * 获取下拉选项（产品、供应商、仓库）
 * @returns {Promise}
 */
export function getDropdownOptions() {
  return request({
    url: '/inbound_record/dropdown-options',
    method: 'get'
  })
}

/**
 * 获取库位下拉选项
 * @param {Number} warehouse_id 仓库ID
 * @returns {Promise}
 */
export function getPositionOptions(warehouse_id) {
  return request({
    url: `/inbound_record/positions/${warehouse_id}`,
    method: 'get'
  })
}