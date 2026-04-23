<template>
  <div class="category-container">
    <div class="category-section">
      <div class="section-header">
        <h3>分类管理</h3>
      </div>
      
      <!-- 搜索区域 -->
      <div class="search-container">
        <el-form :inline="true" :model="searchForm" class="search-form">
          <el-form-item label="分类名称">
            <el-input
              v-model="searchForm.category_name"
              placeholder="请输入分类名称"
              clearable
              style="width: 200px;"
            />
          </el-form-item>
          <el-form-item label="状态">
            <el-select
              v-model="searchForm.status"
              placeholder="请选择状态"
              clearable
              style="width: 120px;"
            >
              <el-option label="正常" :value="1" />
              <el-option label="禁用" :value="0" />
            </el-select>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="handleSearch">搜索</el-button>
            <el-button @click="handleReset">重置</el-button>
            <el-button type="success" @click="handleAdd">添加分类</el-button>
          </el-form-item>
        </el-form>
      </div>

      <!-- 表格区域 -->
      <div class="table-container">
        <el-table
          v-loading="loading"
          :data="tableData"
          border
          style="width: 100%"
        >
          <el-table-column prop="category_name" label="分类名称" />
          <el-table-column prop="sort_order" label="序号"  />
          <el-table-column prop="status" label="状态" >
            <template slot-scope="scope">
              <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
                {{ scope.row.status === 1 ? '正常' : '禁用' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="remark" label="备注" show-overflow-tooltip />
          <el-table-column prop="created_time" label="创建时间" >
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
              <el-button size="mini" @click="handleEdit(scope.row)">编辑</el-button>
              <el-button
                size="mini"
                type="danger"
                @click="handleDelete(scope.row)"
              >
                删除
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>

      <!-- 分页区域 -->
      <div class="pagination-container">
        <el-pagination
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
          :current-page="pagination.page"
          :page-sizes="[10, 20, 50, 100]"
          :page-size="pagination.page_size"
          layout="total, sizes, prev, pager, next, jumper"
          :total="pagination.total"
        >
        </el-pagination>
      </div>
    </div>

    <!-- 添加/编辑对话框 -->
    <el-dialog
      :title="dialogTitle"
      :visible.sync="dialogVisible"
      width="500px"
      @close="handleDialogClose"
    >
      <el-form
        ref="categoryForm"
        :model="categoryForm"
        :rules="categoryRules"
        label-width="80px"
      >
        <el-form-item label="分类名称" prop="category_name">
          <el-input
            v-model="categoryForm.category_name"
            placeholder="请输入分类名称"
          />
        </el-form-item>
        <el-form-item label="序号" prop="sort_order">
          <el-input-number
            v-model="categoryForm.sort_order"
            :min="0"
            :max="9999"
            style="width: 100%;"
          />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-radio-group v-model="categoryForm.status">
            <el-radio :label="1">正常</el-radio>
            <el-radio :label="0">禁用</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="备注" prop="remark">
          <el-input
            v-model="categoryForm.remark"
            type="textarea"
            :rows="3"
            placeholder="请输入备注"
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import {
  getProductCategoryList,
  createProductCategory,
  updateProductCategory,
  deleteProductCategory
} from '@/api/product_category'

export default {
  name: 'Category',
  data() {
    return {
      // 加载状态
      loading: false,
      
      // 搜索表单
      searchForm: {
        category_name: '',
        status: null
      },
      
      // 表格数据
      tableData: [],
      
      // 分页信息
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      
      // 对话框控制
      dialogVisible: false,
      isEdit: false,
      editId: null,
      
      // 分类表单
      categoryForm: {
        category_name: '',
        sort_order: 0,
        status: 1,
        remark: ''
      },
      
      // 表单验证规则
      categoryRules: {
        category_name: [
          { required: true, message: '请输入分类名称', trigger: 'blur' },
          { min: 1, max: 100, message: '长度在 1 到 100 个字符', trigger: 'blur' }
        ],
        sort_order: [
          { required: true, message: '请输入序号', trigger: 'blur' }
        ],
        status: [
          { required: true, message: '请选择状态', trigger: 'change' }
        ]
      }
    }
  },
  
  computed: {
    // 对话框标题
    dialogTitle() {
      return this.isEdit ? '编辑分类' : '添加分类'
    }
  },
  
  mounted() {
    this.getCategoryList()
  },
  
  methods: {
    // 获取分类列表
    async getCategoryList() {
      this.loading = true
      try {
        const params = {
          page: this.pagination.page,
          page_size: this.pagination.page_size,
          ...this.searchForm
        }
        
        // 过滤空值参数
        Object.keys(params).forEach(key => {
          if (params[key] === '' || params[key] === null || params[key] === undefined) {
            delete params[key]
          }
        })
        
        const response = await getProductCategoryList(params)
        if (response.code === 1000) {
          this.tableData = response.data.items
          this.pagination.total = response.data.total
          this.pagination.page = response.data.page
          this.pagination.page_size = response.data.page_size
        } else {
          this.$message.error(response.msg || '获取分类列表失败')
        }
      } catch (error) {
        console.error('获取分类列表失败:', error)
        this.$message.error('获取分类列表失败')
      } finally {
        this.loading = false
      }
    },
    
    // 搜索
    handleSearch() {
      this.pagination.page = 1
      this.getCategoryList()
    },
    
    // 重置搜索
    handleReset() {
      this.searchForm = {
        category_name: '',
        status: null
      }
      this.pagination.page = 1
      this.getCategoryList()
    },
    
    // 分页大小改变
    handleSizeChange(val) {
      this.pagination.page_size = val
      this.pagination.page = 1
      this.getCategoryList()
    },
    
    // 当前页改变
    handleCurrentChange(val) {
      this.pagination.page = val
      this.getCategoryList()
    },
    
    // 添加分类
    handleAdd() {
      this.isEdit = false
      this.editId = null
      this.categoryForm = {
        category_name: '',
        sort_order: 0,
        status: 1,
        remark: ''
      }
      this.dialogVisible = true
    },
    
    // 编辑分类
    handleEdit(row) {
      this.isEdit = true
      this.editId = row.id
      this.categoryForm = {
        category_name: row.category_name,
        sort_order: row.sort_order,
        status: row.status,
        remark: row.remark || ''
      }
      this.dialogVisible = true
    },
    
    // 删除分类
    handleDelete(row) {
      this.$confirm('确认删除该分类吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          const response = await deleteProductCategory(row.id)
          if (response.code === 1000) {
            this.$message.success('删除成功')
            this.getCategoryList()
          } else {
            this.$message.error(response.msg || '删除失败')
          }
        } catch (error) {
          console.error('删除分类失败:', error)
          this.$message.error('删除失败')
        }
      })
    },
    
    // 提交表单
    handleSubmit() {
      this.$refs.categoryForm.validate(async (valid) => {
        if (valid) {
          try {
            let response
            if (this.isEdit) {
              response = await updateProductCategory(this.editId, this.categoryForm)
            } else {
              response = await createProductCategory(this.categoryForm)
            }
            
            if (response.code === 1000) {
              this.$message.success(this.isEdit ? '更新成功' : '创建成功')
              this.dialogVisible = false
              this.getCategoryList()
            } else {
              this.$message.error(response.msg || (this.isEdit ? '更新失败' : '创建失败'))
            }
          } catch (error) {
            console.error('提交失败:', error)
            this.$message.error(this.isEdit ? '更新失败' : '创建失败')
          }
        }
      })
    },
    
    // 关闭对话框
    handleDialogClose() {
      this.$refs.categoryForm.resetFields()
    },
    
    // 格式化时间
    formatTime(time) {
      if (!time) return ''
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
/* 分类管理容器 */
.category-container {
  width: 100%;
  height: 100%;
  padding: 20px;
  background: #f5f5f5;
}

/* 分类区域 */
.category-section {
  background: white;
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

/* 区域标题 */
.section-header {
  padding: 20px;
  background: #f8f9fa;
  border-bottom: 1px solid #e9ecef;
  
  h3 {
    margin: 0;
    color: #333;
    font-size: 18px;
    font-weight: 500;
  }
}

/* 搜索容器 */
.search-container {
  padding: 20px;
  background: white;
  border-bottom: 1px solid #e9ecef;
  
  .search-form {
    margin: 0;
    
    .el-form-item {
      margin-bottom: 0;
    }
  }
}

/* 表格容器 */
.table-container {
  padding: 20px;
}

/* 分页容器 */
.pagination-container {
  padding: 20px;
  text-align: right;
  border-top: 1px solid #e9ecef;
}

/* 对话框底部 */
.dialog-footer {
  text-align: right;
}
</style>