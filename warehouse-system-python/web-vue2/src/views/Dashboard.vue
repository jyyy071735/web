<template>
  <div class="dashboard">
    <!-- 页面内容 -->
    <div class="page-content">
      <!-- 库存总览卡片 -->
      <el-row :gutter="20" class="overview-cards">
        <el-col :span="6">
          <el-card shadow="hover" class="overview-card">
            <div class="card-content">
              <div class="card-icon" style="background-color: #409EFF">
                <i class="el-icon-goods"></i>
              </div>
              <div class="card-info">
                <div class="card-title">总产品数</div>
                <div class="card-value">{{ overview.total_products }}</div>
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card shadow="hover" class="overview-card">
            <div class="card-content">
              <div class="card-icon" style="background-color: #67C23A">
                <i class="el-icon-box"></i>
              </div>
              <div class="card-info">
                <div class="card-title">总库存量</div>
                <div class="card-value">{{ overview.total_stock }}</div>
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card shadow="hover" class="overview-card">
            <div class="card-content">
              <div class="card-icon" style="background-color: #E6A23C">
                <i class="el-icon-download"></i>
              </div>
              <div class="card-info">
                <div class="card-title">总入库量</div>
                <div class="card-value">{{ overview.total_inbound }}</div>
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card shadow="hover" class="overview-card">
            <div class="card-content">
              <div class="card-icon" style="background-color: #F56C6C">
                <i class="el-icon-upload2"></i>
              </div>
              <div class="card-info">
                <div class="card-title">总出库量</div>
                <div class="card-value">{{ overview.total_outbound }}</div>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>

      <!-- 图表区域 -->
      <el-row :gutter="20" class="chart-container">
        <!-- 入库出库趋势图 -->
        <el-col :span="16">
          <el-card class="chart-card">
            <div slot="header" class="chart-header">
              <span>入库出库趋势</span>
            </div>
            <div ref="trendChart" class="chart"></div>
          </el-card>
        </el-col>
        <!-- 产品分类库存占比图 -->
        <el-col :span="8">
          <el-card class="chart-card">
            <div slot="header" class="chart-header">
              <span>产品分类库存占比</span>
            </div>
            <div ref="pieChart" class="chart"></div>
          </el-card>
        </el-col>
      </el-row>
    </div>
  </div>
</template>

<script>
import { getDashboardData } from '@/api/dashboard'
import echarts from 'echarts'

export default {
  name: 'Dashboard',
  data() {
    return {
      // 库存总览数据
      overview: {
        total_products: 0,
        total_stock: 0,
        total_inbound: 0,
        total_outbound: 0
      },
      // 趋势图实例
      trendChart: null,
      // 饼图实例
      pieChart: null,
      // 趋势数据
      trendData: [],
      // 分类库存数据
      categoryStock: []
    }
  },
  mounted() {
    // 获取数据
    this.fetchData()
    // 监听窗口大小变化
    window.addEventListener('resize', this.handleResize)
  },
  beforeDestroy() {
    // 移除监听器
    window.removeEventListener('resize', this.handleResize)
    // 销毁图表实例
    if (this.trendChart) {
      this.trendChart.dispose()
    }
    if (this.pieChart) {
      this.pieChart.dispose()
    }
  },
  methods: {
    // 获取仪表板数据
    async fetchData() {
      try {
        const response = await getDashboardData()
        if (response.code === 1000) {
          const { overview, trend, category_stock } = response.data
          this.overview = overview
          this.trendData = trend
          this.categoryStock = category_stock
          // 初始化图表
          this.$nextTick(() => {
            this.initTrendChart()
            this.initPieChart()
          })
        }
      } catch (error) {
        console.error('获取仪表板数据失败:', error)
        this.$message.error('获取仪表板数据失败')
      }
    },
    // 初始化趋势图
    initTrendChart() {
      if (!this.trendChart) {
        this.trendChart = echarts.init(this.$refs.trendChart)
      }
      
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        legend: {
          data: ['入库量', '出库量']
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: this.trendData.map(item => item.date)
        },
        yAxis: {
          type: 'value'
        },
        series: [
          {
            name: '入库量',
            type: 'line',
            smooth: true,
            data: this.trendData.map(item => item.inbound),
            itemStyle: {
              color: '#E6A23C'
            }
          },
          {
            name: '出库量',
            type: 'line',
            smooth: true,
            data: this.trendData.map(item => item.outbound),
            itemStyle: {
              color: '#F56C6C'
            }
          }
        ]
      }
      
      this.trendChart.setOption(option)
    },
    // 初始化饼图
    initPieChart() {
      if (!this.pieChart) {
        this.pieChart = echarts.init(this.$refs.pieChart)
      }
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{b}: {c} ({d}%)'
        },
        legend: {
          orient: 'vertical',
          right: 10,
          top: 'center',
          data: this.categoryStock.map(item => item.category_name)
        },
        series: [
          {
            name: '库存占比',
            type: 'pie',
            radius: ['50%', '70%'],
            center: ['40%', '50%'],
            avoidLabelOverlap: false,
            label: {
              show: false,
              position: 'center'
            },
            emphasis: {
              label: {
                show: true,
                fontSize: '16',
                fontWeight: 'bold'
              }
            },
            labelLine: {
              show: false
            },
            data: this.categoryStock.map(item => ({
              name: item.category_name,
              value: item.stock_quantity
            }))
          }
        ]
      }
      
      this.pieChart.setOption(option)
    },
    // 处理窗口大小变化
    handleResize() {
      if (this.trendChart) {
        this.trendChart.resize()
      }
      if (this.pieChart) {
        this.pieChart.resize()
      }
    }
  }
}
</script>

<style lang="scss" scoped>
/* 仪表板容器 */
.dashboard {
  width: 100%;
  height: 100%;
}

/* 页面内容 */
.page-content {
  padding: 20px;
  background: #f0f2f5;
  min-height: 100%;
}

/* 总览卡片样式 */
.overview-cards {
  margin-bottom: 20px;

  .overview-card {
    .card-content {
      display: flex;
      align-items: center;

      .card-icon {
        width: 48px;
        height: 48px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 16px;

        i {
          font-size: 24px;
          color: #fff;
        }
      }

      .card-info {
        .card-title {
          font-size: 14px;
          color: #909399;
          margin-bottom: 8px;
        }

        .card-value {
          font-size: 24px;
          font-weight: bold;
          color: #303133;
        }
      }
    }
  }
}

/* 图表容器样式 */
.chart-container {
  .chart-card {
    .chart-header {
      padding: 0;
      font-size: 16px;
      font-weight: bold;
      color: #303133;
    }

    .chart {
      height: 350px;
    }
  }
}
</style>