import Vue from 'vue'
import VueRouter from 'vue-router'

Vue.use(VueRouter)

const routes = [
  // 登录页面
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    hidden: true
  },
  // 主布局路由
  {
    path: '/',
    component: () => import('../layout/index.vue'),
    redirect: '/dashboard',
    children: [
      // 首页
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('../views/Dashboard.vue')
      },
      // 分类管理
      {
        path: 'category',
        name: 'Category',
        component: () => import('../views/Category.vue')
      },
      // 产品管理
      {
        path: 'product',
        name: 'Product',
        component: () => import('../views/Product.vue')
      },
      // 客户管理
      {
        path: 'customer',
        name: 'Customer',
        component: () => import('../views/Customer.vue')
      },
      // 供应商管理
      {
        path: 'supplier',
        name: 'Supplier',
        component: () => import('../views/Supplier.vue')
      },
      // 仓库管理
      {
        path: 'warehouse',
        name: 'Warehouse',
        component: () => import('../views/Warehouse.vue')
      },
      // 入库管理
      {
        path: 'inbound',
        name: 'Inbound',
        component: () => import('../views/Inbound.vue')
      },
      // 出库管理
      {
        path: 'outbound',
        name: 'Outbound',
        component: () => import('../views/Outbound.vue')
      },
      // 管理员管理
      {
        path: 'admin',
        name: 'Admin',
        component: () => import('../views/Admin.vue')
      }
    ]
  }
]

const router = new VueRouter({
  mode: 'history',
  base: process.env.BASE_URL,
  routes
})

// 路由守卫 - 检查登录状态
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  
  // 如果访问登录页面
  if (to.path === '/login') {
    if (token) {
      // 已登录，重定向到首页
      next({ path: '/dashboard' })
    } else {
      // 未登录，正常访问登录页
      next()
    }
  } else {
    // 访问其他页面
    if (token) {
      // 已登录，正常访问
      next()
    } else {
      // 未登录，重定向到登录页
      next({ path: '/login' })
    }
  }
})

export default router