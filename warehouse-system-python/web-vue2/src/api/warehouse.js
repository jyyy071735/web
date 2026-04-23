import request from '@/utils/request'

// 获取仓库列表（无分页）
export function getWarehouseList(params) {
  return request({
    url: '/warehouse/list',
    method: 'get',
    params
  })
}

// 获取仓库详情
export function getWarehouseDetail(id) {
  return request({
    url: `/warehouse/detail/${id}`,
    method: 'get'
  })
}

// 创建仓库
export function createWarehouse(data) {
  return request({
    url: '/warehouse/create',
    method: 'post',
    data
  })
}

// 更新仓库
export function updateWarehouse(id, data) {
  return request({
    url: `/warehouse/update/${id}`,
    method: 'put',
    data
  })
}

// 删除仓库
export function deleteWarehouse(id) {
  return request({
    url: `/warehouse/delete/${id}`,
    method: 'delete'
  })
}