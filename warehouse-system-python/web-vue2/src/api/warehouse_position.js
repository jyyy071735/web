import request from '@/utils/request'

// 获取库位列表（分页）
export function getWarehousePositionList(params) {
  return request({
    url: '/warehouse_position/list',
    method: 'get',
    params
  })
}

// 获取库位详情
export function getWarehousePositionDetail(id) {
  return request({
    url: `/warehouse_position/detail/${id}`,
    method: 'get'
  })
}

// 创建库位
export function createWarehousePosition(data) {
  return request({
    url: '/warehouse_position/create',
    method: 'post',
    data
  })
}

// 更新库位
export function updateWarehousePosition(id, data) {
  return request({
    url: `/warehouse_position/update/${id}`,
    method: 'put',
    data
  })
}

// 删除库位
export function deleteWarehousePosition(id) {
  return request({
    url: `/warehouse_position/delete/${id}`,
    method: 'delete'
  })
}