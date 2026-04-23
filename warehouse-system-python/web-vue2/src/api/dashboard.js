import request from '@/utils/request'

// 获取仪表板数据
export function getDashboardData() {
  return request({
    url: '/dashboard/data',
    method: 'get'
  })
}