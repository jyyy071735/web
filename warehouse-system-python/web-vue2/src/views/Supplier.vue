<template>
  <div class="supplier">
    <!-- 搜索区域 -->
    <div class="search-area">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="供应商名称">
          <el-input v-model="searchForm.supplier_name" placeholder="请输入供应商名称" clearable></el-input>
        </el-form-item>
        <el-form-item label="联系人">
          <el-input v-model="searchForm.contact_person" placeholder="请输入联系人" clearable></el-input>
        </el-form-item>
        <el-form-item label="行业">
          <el-input v-model="searchForm.industry" placeholder="请输入行业" clearable></el-input>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
          <el-button type="success" @click="handleAdd">添加供应商</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 表格区域 -->
    <div class="table-area">
      <el-table :data="tableData" border style="width: 100%" v-loading="loading">
        <el-table-column prop="supplier_name" label="供应商名称"></el-table-column>
        <el-table-column prop="supplier_short_name" label="供应商简称"></el-table-column>
        <el-table-column prop="contact_person" label="联系人"></el-table-column>
        <el-table-column prop="contact_phone" label="联系电话"></el-table-column>
        <el-table-column prop="address" label="地址"></el-table-column>
        <el-table-column prop="salesperson" label="业务员"></el-table-column>
        <el-table-column prop="salesperson_phone" label="业务员联系电话"></el-table-column>
        <el-table-column prop="industry" label="行业"></el-table-column>
        <el-table-column prop="remark" label="备注" show-overflow-tooltip></el-table-column>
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
        :page-size="pagination.page_size"
        layout="total, sizes, prev, pager, next, jumper"
        :total="pagination.total">
      </el-pagination>
    </div>

    <!-- 添加/编辑对话框 -->
    <el-dialog
      :title="dialogTitle"
      :visible.sync="dialogVisible"
      width="800px"
      @close="handleDialogClose">
      <el-form ref="form" :model="form" :rules="rules" label-width="120px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="供应商名称" prop="supplier_name">
              <el-input v-model="form.supplier_name" placeholder="请输入供应商名称"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="供应商简称" prop="supplier_short_name">
              <el-input v-model="form.supplier_short_name" placeholder="请输入供应商简称"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="联系人" prop="contact_person">
              <el-input v-model="form.contact_person" placeholder="请输入联系人"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="联系电话" prop="contact_phone">
              <el-input v-model="form.contact_phone" placeholder="请输入联系电话"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="业务员" prop="salesperson">
              <el-input v-model="form.salesperson" placeholder="请输入业务员"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="业务员联系电话" prop="salesperson_phone">
              <el-input v-model="form.salesperson_phone" placeholder="请输入业务员联系电话"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="行业" prop="industry">
              <el-input v-model="form.industry" placeholder="请输入行业"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row>
          <el-col :span="24">
            <el-form-item label="地址" prop="address">
              <el-input v-model="form.address" placeholder="请输入地址"></el-input>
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
import { getSupplierList, createSupplier, updateSupplier, deleteSupplier } from '@/api/supplier'

export default {
  name: 'Supplier',
  data() {
    return {
      // 搜索表单
      searchForm: {
        supplier_name: '',
        contact_person: '',
        industry: ''
      },
      // 表格数据
      tableData: [],
      loading: false,
      // 分页信息
      pagination: {
        page: 1,
        page_size: 10,
        total: 0
      },
      // 对话框
      dialogVisible: false,
      dialogTitle: '',
      isEdit: false,
      submitLoading: false,
      // 表单数据
      form: {
        supplier_name: '',
        supplier_short_name: '',
        contact_person: '',
        contact_phone: '',
        address: '',
        salesperson: '',
        salesperson_phone: '',
        industry: '',
        remark: ''
      },
      // 表单验证规则
      rules: {
        supplier_name: [
          { required: true, message: '请输入供应商名称', trigger: 'blur' }
        ]
      }
    }
  },
  created() {
    this.getList()
  },
  methods: {
    // 获取列表数据
    async getList() {
      this.loading = true
      try {
        const params = {
          page: this.pagination.page,
          page_size: this.pagination.page_size,
          ...this.searchForm
        }
        const response = await getSupplierList(params)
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
    // 搜索
    handleSearch() {
      this.pagination.page = 1
      this.getList()
    },
    // 重置
    handleReset() {
      this.searchForm = {
        supplier_name: '',
        contact_person: '',
        industry: ''
      }
      this.pagination.page = 1
      this.getList()
    },
    // 分页大小改变
    handleSizeChange(val) {
      this.pagination.page_size = val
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
      this.dialogTitle = '添加供应商'
      this.isEdit = false
      this.dialogVisible = true
      this.resetForm()
    },
    // 编辑
    handleEdit(row) {
      this.dialogTitle = '编辑供应商'
      this.isEdit = true
      this.dialogVisible = true
      this.form = { ...row }
    },
    // 删除
    handleDelete(row) {
      this.$confirm('此操作将永久删除该供应商, 是否继续?', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          const response = await deleteSupplier(row.id)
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
              response = await updateSupplier(this.form.id, this.form)
            } else {
              response = await createSupplier(this.form)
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
        supplier_name: '',
        supplier_short_name: '',
        contact_person: '',
        contact_phone: '',
        address: '',
        salesperson: '',
        salesperson_phone: '',
        industry: '',
        remark: ''
      }
    }
  }
}
</script>

<style lang="scss" scoped>
/* 供应商管理容器 */
.supplier {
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