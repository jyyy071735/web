<template>
  <div class="app-wrapper">
    <!-- 侧边栏 -->
    <div class="sidebar-container">
      <div class="sidebar-logo">
        <h3>仓库管理系统</h3>
      </div>
      <el-menu
        :default-active="activeMenu"
        class="el-menu-vertical"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#ffffff"
        router
      >
        <el-menu-item index="/dashboard">
          <i class="el-icon-s-home"></i>
          <span slot="title">首页</span>
        </el-menu-item>
        
        <el-menu-item index="/category">
          <i class="el-icon-menu"></i>
          <span slot="title">分类管理</span>
        </el-menu-item>
        
        <el-menu-item index="/product">
          <i class="el-icon-goods"></i>
          <span slot="title">产品管理</span>
        </el-menu-item>
        
        <el-menu-item index="/customer">
          <i class="el-icon-user"></i>
          <span slot="title">客户管理</span>
        </el-menu-item>
        
        <el-menu-item index="/supplier">
          <i class="el-icon-office-building"></i>
          <span slot="title">供应商管理</span>
        </el-menu-item>
        
        <el-menu-item index="/warehouse">
          <i class="el-icon-house"></i>
          <span slot="title">仓库管理</span>
        </el-menu-item>
        
        <el-menu-item index="/inbound">
          <i class="el-icon-download"></i>
          <span slot="title">入库管理</span>
        </el-menu-item>
        
        <el-menu-item index="/outbound">
          <i class="el-icon-upload2"></i>
          <span slot="title">出库管理</span>
        </el-menu-item>
        
        <el-menu-item index="/admin">
          <i class="el-icon-setting"></i>
          <span slot="title">管理员管理</span>
        </el-menu-item>
      </el-menu>
    </div>

    <!-- 主内容区域 -->
    <div class="main-container">
      <!-- 顶部导航栏 -->
      <div class="navbar">
        <div class="navbar-left">
          <span class="breadcrumb">{{ getPageTitle() }}</span>
        </div>
        <div class="navbar-right">
          <el-dropdown @command="handleCommand">
            <span class="el-dropdown-link">
              <i class="el-icon-user-solid"></i>
              管理员
              <i class="el-icon-arrow-down el-icon--right"></i>
            </span>
            <el-dropdown-menu slot="dropdown">
              <el-dropdown-item command="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </el-dropdown>
        </div>
      </div>

      <!-- 页面内容 -->
      <div class="app-main">
        <router-view />
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Layout',
  computed: {
    // 获取当前激活的菜单项
    activeMenu() {
      const route = this.$route
      const { path } = route
      return path
    }
  },
  methods: {
    // 获取页面标题
    getPageTitle() {
      const route = this.$route
      const titleMap = {
        '/dashboard': '首页',
        '/category': '分类管理',
        '/product': '产品管理',
        '/customer': '客户管理',
        '/supplier': '供应商管理',
        '/warehouse': '仓库管理',
        '/inbound': '入库管理',
        '/outbound': '出库管理',
        '/admin': '管理员管理'
      }
      return titleMap[route.path] || '仓库管理系统'
    },
    
    // 处理下拉菜单命令
    handleCommand(command) {
      if (command === 'logout') {
        this.logout()
      }
    },
    
    // 退出登录
    logout() {
      this.$confirm('确定要退出登录吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        // 清除token
        localStorage.removeItem('token')
        // 跳转到登录页
        this.$router.push('/login')
        this.$message.success('退出成功')
      }).catch(() => {
        // 取消退出
      })
    }
  }
}
</script>

<style lang="scss" scoped>
/* 应用包装器 */
.app-wrapper {
  display: flex;
  width: 100%;
  height: 100vh;
}

/* 侧边栏容器 */
.sidebar-container {
  width: 210px;
  background-color: #304156;
  height: 100vh;
  overflow: hidden;
  
  .sidebar-logo {
    height: 50px;
    line-height: 50px;
    text-align: center;
    background-color: #2b2f3a;
    
    h3 {
      color: #fff;
      margin: 0;
      font-size: 16px;
    }
  }
  
  .el-menu {
    border-right: none;
    height: calc(100vh - 50px);
    width: 100% !important;
  }
  
  .el-menu-item {
    &:hover {
      background-color: #263445 !important;
      color: #ffffff !important;
    }
    
    &.is-active {
      background-color: #409EFF !important;
      color: #ffffff !important;
      
      i {
        color: #ffffff !important;
      }
      
      span {
        color: #ffffff !important;
      }
    }
    
    i {
      margin-right: 8px;
    }
  }
}

/* 主内容容器 */
.main-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

/* 顶部导航栏 */
.navbar {
  height: 50px;
  background: #fff;
  box-shadow: 0 1px 4px rgba(0,21,41,.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  
  .navbar-left {
    .breadcrumb {
      font-size: 16px;
      color: #333;
      font-weight: 500;
    }
  }
  
  .navbar-right {
    .el-dropdown-link {
      cursor: pointer;
      color: #333;
      
      &:hover {
        color: #409EFF;
      }
    }
  }
}

/* 主要内容区域 */
.app-main {
  flex: 1;
  padding: 20px;
  background-color: #f0f2f5;
  overflow-y: auto;
}
</style>