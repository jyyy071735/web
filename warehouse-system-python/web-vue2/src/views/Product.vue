<template>
  <div class="product">
    <!-- 搜索区域 -->
    <div class="search-area">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="产品编号">
          <el-input v-model="searchForm.product_code" placeholder="请输入产品编号" clearable></el-input>
        </el-form-item>
        <el-form-item label="产品名称">
          <el-input v-model="searchForm.product_name" placeholder="请输入产品名称" clearable></el-input>
        </el-form-item>
        <el-form-item label="产品分类">
          <el-select v-model="searchForm.category_id" placeholder="请选择产品分类" clearable>
            <el-option
              v-for="item in categoryOptions"
              :key="item.value"
              :label="item.label"
              :value="item.value">
            </el-option>
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
          <el-button type="success" @click="handleAdd">添加产品</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 表格区域 -->
    <div class="table-area">
      <el-table :data="tableData" border style="width: 100%" v-loading="loading">
        <el-table-column prop="product_code" label="产品编号"></el-table-column>
        <el-table-column prop="product_name" label="产品名称"></el-table-column>
        <el-table-column prop="category_name" label="产品分类"></el-table-column>
        <el-table-column prop="short_name" label="简称"></el-table-column>
        <el-table-column prop="model" label="型号"></el-table-column>
        <el-table-column prop="brand" label="品牌"></el-table-column>
        <el-table-column prop="status" label="状态">
          <template slot-scope="scope">
            <el-tag :type="scope.row.status === 1 ? 'success' : scope.row.status === 2 ? 'warning' : 'danger'">
              {{ scope.row.status === 1 ? '正常' : scope.row.status === 2 ? '停产' : '停售' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" fixed="right">
          <template slot-scope="scope">
            <el-button size="mini" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button size="mini" type="danger" @click="handleDelete(scope.row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 分页区域 -->
    <div class="pagination-area">
      <el-pagination
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="pagination.page"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="pagination.size"
        layout="total, sizes, prev, pager, next, jumper"
        :total="pagination.total">
      </el-pagination>
    </div>

    <!-- 添加/编辑对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="1200px" @close="handleDialogClose">
      <el-form :model="form" :rules="rules" ref="form" label-width="100px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="产品编号" prop="product_code">
              <el-input v-model="form.product_code" placeholder="请输入产品编号"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="产品名称" prop="product_name">
              <el-input v-model="form.product_name" placeholder="请输入产品名称"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="产品分类" prop="category_id">
              <el-select v-model="form.category_id" placeholder="请选择产品分类" style="width: 100%">
                <el-option
                  v-for="item in categoryOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value">
                </el-option>
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="简称" prop="short_name">
              <el-input v-model="form.short_name" placeholder="请输入简称"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="型号" prop="model">
              <el-input v-model="form.model" placeholder="请输入型号"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="品牌" prop="brand">
              <el-input v-model="form.brand" placeholder="请输入品牌"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="库存数量" prop="stock_quantity">
              <el-input-number v-model="form.stock_quantity" :min="0" style="width: 100%"></el-input-number>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="进价" prop="purchase_price">
              <el-input-number v-model="form.purchase_price" :min="0" :precision="2" style="width: 100%"></el-input-number>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="售价" prop="sale_price">
              <el-input-number v-model="form.sale_price" :min="0" :precision="2" style="width: 100%"></el-input-number>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态" prop="status">
              <el-select v-model="form.status" placeholder="请选择状态" style="width: 100%">
                <el-option label="正常" :value="1"></el-option>
                <el-option label="停产" :value="2"></el-option>
                <el-option label="停售" :value="3"></el-option>
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="单位" prop="unit">
              <el-input v-model="form.unit" placeholder="请输入单位"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row>
          <el-col :span="24">
            <el-form-item label="备注" prop="remark">
              <el-input v-model="form.remark" type="textarea" :rows="3" placeholder="请输入备注"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取 消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">确 定</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { getProductList, createProduct, updateProduct, deleteProduct, getProductCategoryOptions } from '@/api/product'

export default {
  name: 'Product',
  data() {
    return {
      // 搜索表单
      searchForm: {
        product_code: '',
        product_name: '',
        category_id: ''
      },
      // 表格数据
      tableData: [],
      loading: false,
      // 分页信息
      pagination: {
        page: 1,
        size: 10,
        total: 0
      },
      // 对话框
      dialogVisible: false,
      dialogTitle: '',
      isEdit: false,
      submitLoading: false,
      // 表单数据
      form: {
        product_code: '',
        product_name: '',
        category_id: '',
        short_name: '',
        model: '',
        brand: '',
        stock_quantity: 0,
        purchase_price: 0,
        sale_price: 0,
        status: 1,
        unit: '',
        remark: ''
      },
      // 表单验证规则
      rules: {
        product_code: [
          { required: true, message: '请输入产品编号', trigger: 'blur' }
        ],
        product_name: [
          { required: true, message: '请输入产品名称', trigger: 'blur' }
        ],
        category_id: [
          { required: true, message: '请选择产品分类', trigger: 'change' }
        ]
      },
      // 分类选项
      categoryOptions: []
    }
  },
  created() {
    this.getList()
    this.getCategoryOptions()
  },
  methods: {
    // 获取列表数据
    async getList() {
      this.loading = true
      try {
        const params = {
          page: this.pagination.page,
          size: this.pagination.size,
          ...this.searchForm
        }
        const response = await getProductList(params)
        if (response.code === 1000) {
          this.tableData = response.data.items
          this.pagination.total = response.data.total
        } else {
          this.$message.error(response.msg || '获取数据失败')
        }
      } catch (error) {
        this.$message.error('获取数据失败')
      } finally {
        this.loading = false
      }
    },
    // 获取分类选项
    async getCategoryOptions() {
      try {
        const response = await getProductCategoryOptions()
        if (response.code === 1000) {
          this.categoryOptions = response.data
        }
      } catch (error) {
        console.error('获取分类选项失败:', error)
      }
    },
    // 搜索
    handleSearch() {
      this.pagination.page = 1
      this.getList()
    },
    // 重置
    handleReset() {
      this.searchForm = {
        product_code: '',
        product_name: '',
        category_id: ''
      }
      this.pagination.page = 1
      this.getList()
    },
    // 分页大小改变
    handleSizeChange(val) {
      this.pagination.size = val
      this.pagination.page = 1
      this.getList()
    },
    // 当前页改变
    handleCurrentChange(val) {
      this.pagination.page = val
      this.getList()
    },
    // 添加
    handleAdd() {
      this.dialogTitle = '添加产品'
      this.isEdit = false
      this.dialogVisible = true
      this.resetForm()
    },
    // 编辑
    handleEdit(row) {
      this.dialogTitle = '编辑产品'
      this.isEdit = true
      this.dialogVisible = true
      this.form = { ...row }
    },
    // 删除
    handleDelete(row) {
      this.$confirm('此操作将永久删除该产品, 是否继续?', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          const response = await deleteProduct(row.id)
          if (response.code === 1000) {
            this.$message.success('删除成功')
            this.getList()
          } else {
            this.$message.error(response.msg || '删除失败')
          }
        } catch (error) {
          this.$message.error('删除失败')
        }
      })
    },
    // 提交表单
    handleSubmit() {
      this.$refs.form.validate(async (valid) => {
        if (valid) {
          this.submitLoading = true
          try {
            let response
            if (this.isEdit) {
              response = await updateProduct(this.form.id, this.form)
            } else {
              response = await createProduct(this.form)
            }
            if (response.code === 1000) {
              this.$message.success(this.isEdit ? '更新成功' : '创建成功')
              this.dialogVisible = false
              this.getList()
            } else {
              this.$message.error(response.msg || '操作失败')
            }
          } catch (error) {
            this.$message.error('操作失败')
          } finally {
            this.submitLoading = false
          }
        }
      })
    },
    // 对话框关闭
    handleDialogClose() {
      this.$refs.form.resetFields()
    },
    // 重置表单
    resetForm() {
      this.form = {
        product_code: '',
        product_name: '',
        category_id: '',
        short_name: '',
        model: '',
        brand: '',
        stock_quantity: 0,
        purchase_price: 0,
        sale_price: 0,
        status: 1,
        unit: '',
        remark: ''
      }
    }
  }
}
</script>

<style lang="scss" scoped>
/* 产品管理容器 */
.product {
  padding: 20px;
  background-color: #f5f5f5;
  min-height: 100vh;
}

/* 搜索区域 */
.search-area {
  background: white;
  padding: 20px;
  border-radius: 4px;
  margin-bottom: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.search-form {
  .el-form-item {
    margin-bottom: 0;
  }
}

/* 表格区域 */
.table-area {
  background: white;
  padding: 20px;
  border-radius: 4px;
  margin-bottom: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

/* 分页区域 */
.pagination-area {
  background: white;
  padding: 20px;
  border-radius: 4px;
  text-align: right;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

/* 对话框 */
.dialog-footer {
  text-align: right;
}
</style>