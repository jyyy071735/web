import request from '@/utils/request'

// 获取出库记录列表
export function getOutboundRecordList(params) {
  return request({
    url: '/outbound_record/list',
    method: 'get',
    params
  })
}

// 获取出库记录详情
export function getOutboundRecordDetail(id) {
  return request({
    url: `/outbound_record/detail/${id}`,
    method: 'get'
  })
}

// 创建出库记录
export function createOutboundRecord(data) {
  return request({
    url: '/outbound_record/create',
    method: 'post',
    data
  })
}

// 更新出库记录状态
export function updateOutboundRecord(id, data) {
  return request({
    url: `/outbound_record/update/${id}`,
    method: 'put',
    data
  })
}