<template>
  <div class="warehouse-container">
    <el-row :gutter="20">
      <!-- 左侧仓库管理 -->
      <el-col :span="10">
        <div class="warehouse-section">
          <div class="section-header">
            <h3>仓库管理</h3>
          </div>
          
          <!-- 搜索区域 -->
          <div class="search-container">
            <el-form :inline="true" :model="warehouseSearchForm" class="search-form">
              <el-form-item label="仓库名称">
                <el-input
                  v-model="warehouseSearchForm.warehouse_name"
                  placeholder="请输入仓库名称"
                  clearable
                  style="width: 200px;"
                />
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="handleWarehouseSearch">搜索</el-button>
                <el-button @click="handleWarehouseReset">重置</el-button>
                <el-button type="success" @click="handleWarehouseAdd">添加仓库</el-button>
              </el-form-item>
            </el-form>
          </div>

          <!-- 仓库表格区域 -->
          <div class="table-container">
            <el-table
              v-loading="warehouseLoading"
              :data="warehouseTableData"
              border
              style="width: 100%"
              highlight-current-row
              @current-change="handleWarehouseSelect"
            >
              <el-table-column prop="warehouse_name" label="仓库名称" />
              <el-table-column prop="status" label="状态">
                <template slot-scope="scope">
                  <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
                    {{ scope.row.status === 1 ? '正常' : '禁用' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="manager_name" label="管理员姓名" />
              <el-table-column label="操作" fixed="right" width="150">
                <template slot-scope="scope">
                  <el-button size="mini" @click="handleWarehouseEdit(scope.row)">编辑</el-button>
                  <el-button
                    size="mini"
                    type="danger"
                    @click="handleWarehouseDelete(scope.row)"
                  >
                    删除
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
          </div>
        </div>
      </el-col>

      <!-- 右侧库位管理 -->
      <el-col :span="14">
        <div class="position-section">
          <div class="section-header">
            <h3>库位管理</h3>
            <span v-if="selectedWarehouse" class="selected-warehouse">
              当前仓库：{{ selectedWarehouse.warehouse_name }}
            </span>
          </div>
          
          <!-- 库位操作区域 -->
          <div class="search-container" v-if="selectedWarehouse">
            <el-form :inline="true" class="search-form">
              <el-form-item>
                <el-button type="success" @click="handlePositionAdd">添加库位</el-button>
              </el-form-item>
            </el-form>
          </div>

          <!-- 库位表格区域 -->
          <div class="table-container" v-if="selectedWarehouse">
            <el-table
              v-loading="positionLoading"
              :data="positionTableData"
              border
              style="width: 100%"
            >
              <el-table-column prop="position_name" label="库位名称" />
              <el-table-column prop="position_code" label="库位编号" />
              <el-table-column prop="status" label="状态">
                <template slot-scope="scope">
                  <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
                    {{ scope.row.status === 1 ? '正常' : '禁用' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="remark" label="备注" />
              <el-table-column prop="created_time" label="创建时间">
                <template slot-scope="scope">
                  {{ formatTime(scope.row.created_time) }}
                </template>
              </el-table-column>
              <el-table-column prop="updated_time" label="更新时间">
                <template slot-scope="scope">
                  {{ formatTime(scope.row.updated_time) }}
                </template>
              </el-table-column>
              <el-table-column label="操作" fixed="right" width="150">
                <template slot-scope="scope">
                  <el-button size="mini" @click="handlePositionEdit(scope.row)">编辑</el-button>
                  <el-button
                    size="mini"
                    type="danger"
                    @click="handlePositionDelete(scope.row)"
                  >
                    删除
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
          </div>

          <!-- 库位分页区域 -->
          <div class="pagination-container" v-if="selectedWarehouse">
            <el-pagination
              @size-change="handlePositionSizeChange"
              @current-change="handlePositionCurrentChange"
              :current-page="positionPagination.page"
              :page-sizes="[10, 20, 50, 100]"
              :page-size="positionPagination.pageSize"
              layout="total, sizes, prev, pager, next, jumper"
              :total="positionPagination.total"
            />
          </div>

          <!-- 未选择仓库提示 -->
          <div class="no-warehouse-selected" v-if="!selectedWarehouse">
            <p>请先选择左侧仓库查看库位信息</p>
          </div>
        </div>
      </el-col>
    </el-row>

    <!-- 仓库添加/编辑对话框 -->
    <el-dialog
      :title="warehouseDialogTitle"
      :visible.sync="warehouseDialogVisible"
      width="600px"
      @close="handleWarehouseDialogClose"
    >
      <el-form
        ref="warehouseForm"
        :model="warehouseForm"
        :rules="warehouseRules"
        label-width="120px"
      >
        <el-form-item label="仓库编号" prop="warehouse_code">
          <el-input
            v-model="warehouseForm.warehouse_code"
            placeholder="请输入仓库编号（唯一）"
          />
        </el-form-item>
        <el-form-item label="仓库名称" prop="warehouse_name">
          <el-input
            v-model="warehouseForm.warehouse_name"
            placeholder="请输入仓库名称"
          />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="warehouseForm.status" placeholder="请选择状态">
            <el-option label="正常" :value="1" />
            <el-option label="禁用" :value="0" />
          </el-select>
        </el-form-item>
        <el-form-item label="管理员姓名" prop="manager_name">
          <el-input
            v-model="warehouseForm.manager_name"
            placeholder="请输入管理员姓名"
          />
        </el-form-item>
        <el-form-item label="管理员联系方式" prop="manager_phone">
          <el-input
            v-model="warehouseForm.manager_phone"
            placeholder="请输入管理员联系方式"
          />
        </el-form-item>
        <el-form-item label="仓库地址" prop="warehouse_address">
          <el-input
            v-model="warehouseForm.warehouse_address"
            type="textarea"
            :rows="3"
            placeholder="请输入仓库地址"
          />
        </el-form-item>
        <el-form-item label="备注" prop="remark">
          <el-input
            v-model="warehouseForm.remark"
            type="textarea"
            :rows="3"
            placeholder="请输入备注"
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="warehouseDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleWarehouseSubmit" :loading="warehouseSubmitLoading">确定</el-button>
      </div>
    </el-dialog>

    <!-- 库位添加/编辑对话框 -->
    <el-dialog
      :title="positionDialogTitle"
      :visible.sync="positionDialogVisible"
      width="500px"
      @close="handlePositionDialogClose"
    >
      <el-form
        ref="positionForm"
        :model="positionForm"
        :rules="positionRules"
        label-width="100px"
      >
        <el-form-item label="库位名称" prop="position_name">
          <el-input
            v-model="positionForm.position_name"
            placeholder="请输入库位名称"
          />
        </el-form-item>
        <el-form-item label="库位编号" prop="position_code">
          <el-input
            v-model="positionForm.position_code"
            placeholder="请输入库位编号"
          />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="positionForm.status" placeholder="请选择状态">
            <el-option label="正常" :value="1" />
            <el-option label="禁用" :value="0" />
          </el-select>
        </el-form-item>
        <el-form-item label="备注" prop="remark">
          <el-input
            v-model="positionForm.remark"
            type="textarea"
            :rows="3"
            placeholder="请输入备注"
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="positionDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handlePositionSubmit" :loading="positionSubmitLoading">确定</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { getWarehouseList, createWarehouse, updateWarehouse, deleteWarehouse } from '@/api/warehouse'
import { getWarehousePositionList, createWarehousePosition, updateWarehousePosition, deleteWarehousePosition } from '@/api/warehouse_position'

export default {
  name: 'Warehouse',
  data() {
    return {
      // 仓库相关数据
      warehouseLoading: false,
      warehouseSubmitLoading: false,
      warehouseSearchForm: {
        warehouse_name: ''
      },
      warehouseTableData: [],
      selectedWarehouse: null,
      
      // 仓库对话框控制
      warehouseDialogVisible: false,
      warehouseIsEdit: false,
      warehouseForm: {
        id: null,
        warehouse_code: '',
        warehouse_name: '',
        status: 1,
        manager_name: '',
        manager_phone: '',
        warehouse_address: '',
        remark: ''
      },
      
      // 库位相关数据
      positionLoading: false,
      positionSubmitLoading: false,
      positionTableData: [],
      positionPagination: {
        page: 1,
        pageSize: 10,
        total: 0
      },
      
      // 库位对话框控制
      positionDialogVisible: false,
      positionIsEdit: false,
      positionForm: {
        id: null,
        position_name: '',
        position_code: '',
        status: 1,
        remark: '',
        warehouse_id: null
      },
      
      // 表单验证规则
      warehouseRules: {
        warehouse_code: [
          { required: true, message: '请输入仓库编号', trigger: 'blur' },
          { max: 50, message: '仓库编号长度不能超过50个字符', trigger: 'blur' }
        ],
        warehouse_name: [
          { required: true, message: '请输入仓库名称', trigger: 'blur' },
          { max: 100, message: '仓库名称长度不能超过100个字符', trigger: 'blur' }
        ],
        status: [
          { required: true, message: '请选择状态', trigger: 'change' }
        ],
        manager_name: [
          { required: true, message: '请输入管理员姓名', trigger: 'blur' },
          { max: 50, message: '管理员姓名长度不能超过50个字符', trigger: 'blur' }
        ],
        manager_phone: [
          { required: true, message: '请输入管理员联系方式', trigger: 'blur' },
          { max: 20, message: '联系方式长度不能超过20个字符', trigger: 'blur' }
        ],
        warehouse_address: [
          { max: 200, message: '仓库地址长度不能超过200个字符', trigger: 'blur' }
        ],
        remark: [
          { max: 500, message: '备注长度不能超过500个字符', trigger: 'blur' }
        ]
      },
      
      positionRules: {
        position_name: [
          { required: true, message: '请输入库位名称', trigger: 'blur' },
          { max: 100, message: '库位名称长度不能超过100个字符', trigger: 'blur' }
        ],
        position_code: [
          { required: true, message: '请输入库位编号', trigger: 'blur' },
          { max: 50, message: '库位编号长度不能超过50个字符', trigger: 'blur' }
        ],
        status: [
          { required: true, message: '请选择状态', trigger: 'change' }
        ],
        remark: [
          { max: 500, message: '备注长度不能超过500个字符', trigger: 'blur' }
        ]
      }
    }
  },
  
  computed: {
    // 仓库对话框标题
    warehouseDialogTitle() {
      return this.warehouseIsEdit ? '编辑仓库' : '添加仓库'
    },
    
    // 库位对话框标题
    positionDialogTitle() {
      return this.positionIsEdit ? '编辑库位' : '添加库位'
    }
  },
  
  mounted() {
    this.getWarehouseList()
  },
  
  methods: {
    // 获取仓库列表数据
    async getWarehouseList() {
      this.warehouseLoading = true
      try {
        const params = {
          warehouse_name: this.warehouseSearchForm.warehouse_name || undefined
        }
        
        const response = await getWarehouseList(params)
        this.warehouseTableData = response.data
      } catch (error) {
        this.$message.error('获取仓库列表失败')
      } finally {
        this.warehouseLoading = false
      }
    },
    
    // 仓库搜索
    handleWarehouseSearch() {
      this.getWarehouseList()
    },
    
    // 重置仓库搜索
    handleWarehouseReset() {
      this.warehouseSearchForm.warehouse_name = ''
      this.getWarehouseList()
    },
    
    // 选择仓库
    handleWarehouseSelect(row) {
      this.selectedWarehouse = row
      if (row) {
        this.positionPagination.page = 1
        this.getPositionList()
      }
    },
    
    // 添加仓库
    handleWarehouseAdd() {
      this.warehouseIsEdit = false
      this.warehouseForm = {
        id: null,
        warehouse_code: '',
        warehouse_name: '',
        status: 1,
        manager_name: '',
        manager_phone: '',
        warehouse_address: '',
        remark: ''
      }
      this.warehouseDialogVisible = true
    },
    
    // 编辑仓库
    handleWarehouseEdit(row) {
      this.warehouseIsEdit = true
      this.warehouseForm = { ...row }
      this.warehouseDialogVisible = true
    },
    
    // 删除仓库
    handleWarehouseDelete(row) {
      this.$confirm('确定要删除该仓库吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          await deleteWarehouse(row.id)
          this.$message.success('删除成功')
          this.getWarehouseList()
          // 如果删除的是当前选中的仓库，清空选择
          if (this.selectedWarehouse && this.selectedWarehouse.id === row.id) {
            this.selectedWarehouse = null
            this.positionTableData = []
          }
        } catch (error) {
          this.$message.error(error.response?.data?.msg || '删除失败')
        }
      })
    },
    
    // 提交仓库表单
    handleWarehouseSubmit() {
      this.$refs.warehouseForm.validate(async (valid) => {
        if (valid) {
          this.warehouseSubmitLoading = true
          try {
            if (this.warehouseIsEdit) {
              await updateWarehouse(this.warehouseForm.id, this.warehouseForm)
              this.$message.success('更新成功')
            } else {
              await createWarehouse(this.warehouseForm)
              this.$message.success('创建成功')
            }
            this.warehouseDialogVisible = false
            this.getWarehouseList()
          } catch (error) {
            this.$message.error(error.response?.data?.msg || '操作失败')
          } finally {
            this.warehouseSubmitLoading = false
          }
        }
      })
    },
    
    // 关闭仓库对话框
    handleWarehouseDialogClose() {
      this.$refs.warehouseForm.resetFields()
    },
    
    // 获取库位列表数据
    async getPositionList() {
      if (!this.selectedWarehouse) return
      
      this.positionLoading = true
      try {
        const params = {
          page: this.positionPagination.page,
          page_size: this.positionPagination.pageSize,
          warehouse_id: this.selectedWarehouse.id
        }
        
        const response = await getWarehousePositionList(params)
        this.positionTableData = response.data.items
        this.positionPagination.total = response.data.total
      } catch (error) {
        this.$message.error('获取库位列表失败')
      } finally {
        this.positionLoading = false
      }
    },
    
    // 库位分页大小改变
    handlePositionSizeChange(val) {
      this.positionPagination.pageSize = val
      this.positionPagination.page = 1
      this.getPositionList()
    },
    
    // 库位当前页改变
    handlePositionCurrentChange(val) {
      this.positionPagination.page = val
      this.getPositionList()
    },
    
    // 添加库位
    handlePositionAdd() {
      this.positionIsEdit = false
      this.positionForm = {
        id: null,
        position_name: '',
        position_code: '',
        status: 1,
        remark: '',
        warehouse_id: this.selectedWarehouse.id
      }
      this.positionDialogVisible = true
    },
    
    // 编辑库位
    handlePositionEdit(row) {
      this.positionIsEdit = true
      this.positionForm = { ...row }
      this.positionDialogVisible = true
    },
    
    // 删除库位
    handlePositionDelete(row) {
      this.$confirm('确定要删除该库位吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          await deleteWarehousePosition(row.id)
          this.$message.success('删除成功')
          this.getPositionList()
        } catch (error) {
          this.$message.error(error.response?.data?.msg || '删除失败')
        }
      })
    },
    
    // 提交库位表单
    handlePositionSubmit() {
      this.$refs.positionForm.validate(async (valid) => {
        if (valid) {
          this.positionSubmitLoading = true
          try {
            if (this.positionIsEdit) {
              await updateWarehousePosition(this.positionForm.id, this.positionForm)
              this.$message.success('更新成功')
            } else {
              await createWarehousePosition(this.positionForm)
              this.$message.success('创建成功')
            }
            this.positionDialogVisible = false
            this.getPositionList()
          } catch (error) {
            this.$message.error(error.response?.data?.msg || '操作失败')
          } finally {
            this.positionSubmitLoading = false
          }
        }
      })
    },
    
    // 关闭库位对话框
    handlePositionDialogClose() {
      this.$refs.positionForm.resetFields()
    },
    
    // 格式化时间
    formatTime(time) {
      if (!time) return '-'
      const date = new Date(time)
      return date.toLocaleString('zh-CN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.warehouse-container {
  padding: 20px;
  background-color: #fff;
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.warehouse-section,
.position-section {
  background-color: #fff;
  border-radius: 4px;
  border: 1px solid #e4e7ed;
  padding: 20px;
  height: calc(100vh - 120px);
  overflow-y: auto;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #e4e7ed;
  
  h3 {
    margin: 0;
    color: #303133;
  }
  
  .selected-warehouse {
    color: #409eff;
    font-size: 14px;
  }
}

.search-container {
  margin-bottom: 20px;
  padding: 20px;
  background-color: #f5f5f5;
  border-radius: 4px;
  
  .search-form {
    margin: 0;
  }
}

.table-container {
  margin-bottom: 20px;
}

.pagination-container {
  text-align: right;
}

.dialog-footer {
  text-align: right;
}

.no-warehouse-selected {
  text-align: center;
  padding: 100px 0;
  color: #909399;
  
  p {
    margin: 0;
    font-size: 16px;
  }
}
</style>