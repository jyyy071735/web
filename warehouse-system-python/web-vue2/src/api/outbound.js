import request from '@/utils/request'

// 获取出库记录列表
export function getOutboundList(params) {
  return request({
    url: '/outbound_record/list',
    method: 'get',
    params
  })
}

// 创建出库记录
export function createOutbound(data) {
  return request({
    url: '/outbound_record/create',
    method: 'post',
    data
  })
}

// 获取出库记录详情
export function getOutboundDetail(id) {
  return request({
    url: `/outbound_record/detail/${id}`,
    method: 'get'
  })
}

// 更新出库记录状态（弃用）
export function updateOutbound(id, data) {
  return request({
    url: `/outbound_record/update/${id}`,
    method: 'put',
    data
  })
}