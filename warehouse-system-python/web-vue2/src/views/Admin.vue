<template>
  <div class="admin-container">
    <!-- 搜索区域 -->
    <div class="search-container">
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="用户名">
          <el-input
            v-model="searchForm.username"
            placeholder="请输入用户名"
            clearable
            style="width: 200px;"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
          <el-button type="success" @click="handleAdd">添加管理员</el-button>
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
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="username" label="用户名" />
        <el-table-column prop="nickname" label="昵称" />
        <el-table-column prop="is_super" label="管理员类型">
          <template slot-scope="scope">
            <el-tag :type="scope.row.is_super ? 'danger' : 'primary'">
              {{ scope.row.is_super ? '超级管理员' : '普通管理员' }}
            </el-tag>
          </template>
        </el-table-column>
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
        <el-table-column label="操作" fixed="right" width="280">
          <template slot-scope="scope">
            <el-button size="mini" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button size="mini" type="warning" @click="handleChangePassword(scope.row)">修改密码</el-button>
            <el-button
              v-if="!scope.row.is_super"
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
        :page-size="pagination.pageSize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="pagination.total"
      />
    </div>

    <!-- 添加/编辑对话框 -->
    <el-dialog
      :title="dialogTitle"
      :visible.sync="dialogVisible"
      width="500px"
      @close="handleDialogClose"
    >
      <el-form
        ref="adminForm"
        :model="adminForm"
        :rules="adminRules"
        label-width="80px"
      >
        <el-form-item label="用户名" prop="username">
          <el-input
            v-model="adminForm.username"
            :disabled="isEdit"
            placeholder="请输入用户名"
          />
        </el-form-item>
        <el-form-item v-if="!isEdit" label="密码" prop="password">
          <el-input
            v-model="adminForm.password"
            type="password"
            placeholder="请输入密码"
            show-password
          />
        </el-form-item>
        <el-form-item label="昵称" prop="nickname">
          <el-input
            v-model="adminForm.nickname"
            placeholder="请输入昵称"
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">确定</el-button>
      </div>
    </el-dialog>

    <!-- 修改密码对话框 -->
    <el-dialog
      title="修改密码"
      :visible.sync="passwordDialogVisible"
      width="400px"
      @close="handlePasswordDialogClose"
    >
      <el-form
        ref="passwordForm"
        :model="passwordForm"
        :rules="passwordRules"
        label-width="80px"
      >
        <el-form-item label="新密码" prop="password">
          <el-input
            v-model="passwordForm.password"
            type="password"
            placeholder="请输入新密码"
            show-password
          />
        </el-form-item>
        <el-form-item label="确认密码" prop="confirmPassword">
          <el-input
            v-model="passwordForm.confirmPassword"
            type="password"
            placeholder="请再次输入新密码"
            show-password
          />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="passwordDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handlePasswordSubmit" :loading="passwordSubmitLoading">确定</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { getAdminList, createAdmin, updateAdmin, deleteAdmin, changeAdminPassword } from '@/api/admin'

export default {
  name: 'Admin',
  data() {
    // 确认密码验证
    const validateConfirmPassword = (rule, value, callback) => {
      if (value === '') {
        callback(new Error('请再次输入密码'))
      } else if (value !== this.passwordForm.password) {
        callback(new Error('两次输入密码不一致'))
      } else {
        callback()
      }
    }

    return {
      // 加载状态
      loading: false,
      submitLoading: false,
      passwordSubmitLoading: false,
      
      // 搜索表单
      searchForm: {
        username: ''
      },
      
      // 表格数据
      tableData: [],
      
      // 分页信息
      pagination: {
        page: 1,
        pageSize: 10,
        total: 0
      },
      
      // 对话框控制
      dialogVisible: false,
      passwordDialogVisible: false,
      isEdit: false,
      
      // 管理员表单
      adminForm: {
        id: null,
        username: '',
        password: '',
        nickname: ''
      },
      
      // 密码表单
      passwordForm: {
        id: null,
        password: '',
        confirmPassword: ''
      },
      
      // 表单验证规则
      adminRules: {
        username: [
          { required: true, message: '请输入用户名', trigger: 'blur' },
          { min: 1, max: 50, message: '用户名长度在 1 到 50 个字符', trigger: 'blur' }
        ],
        password: [
          { required: true, message: '请输入密码', trigger: 'blur' },
          { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
        ],
        nickname: [
          { required: true, message: '请输入昵称', trigger: 'blur' },
          { max: 50, message: '昵称长度不能超过50个字符', trigger: 'blur' }
        ]
      },
      
      // 密码验证规则
      passwordRules: {
        password: [
          { required: true, message: '请输入新密码', trigger: 'blur' },
          { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
        ],
        confirmPassword: [
          { required: true, validator: validateConfirmPassword, trigger: 'blur' }
        ]
      }
    }
  },
  
  computed: {
    // 对话框标题
    dialogTitle() {
      return this.isEdit ? '编辑管理员' : '添加管理员'
    }
  },
  
  mounted() {
    this.getList()
  },
  
  methods: {
    // 获取列表数据
    async getList() {
      this.loading = true
      try {
        const params = {
          page: this.pagination.page,
          page_size: this.pagination.pageSize,
          username: this.searchForm.username || undefined
        }
        
        const response = await getAdminList(params)
        this.tableData = response.data.items
        this.pagination.total = response.data.total
      } catch (error) {
        this.$message.error('获取管理员列表失败')
      } finally {
        this.loading = false
      }
    },
    
    // 搜索
    handleSearch() {
      this.pagination.page = 1
      this.getList()
    },
    
    // 重置搜索
    handleReset() {
      this.searchForm.username = ''
      this.pagination.page = 1
      this.getList()
    },
    
    // 分页大小改变
    handleSizeChange(val) {
      this.pagination.pageSize = val
      this.pagination.page = 1
      this.getList()
    },
    
    // 当前页改变
    handleCurrentChange(val) {
      this.pagination.page = val
      this.getList()
    },
    
    // 添加管理员
    handleAdd() {
      this.isEdit = false
      this.adminForm = {
        id: null,
        username: '',
        password: '',
        nickname: ''
      }
      this.dialogVisible = true
    },
    
    // 编辑管理员
    handleEdit(row) {
      this.isEdit = true
      this.adminForm = {
        id: row.id,
        username: row.username,
        password: '',
        nickname: row.nickname
      }
      this.dialogVisible = true
    },
    
    // 修改密码
    handleChangePassword(row) {
      this.passwordForm = {
        id: row.id,
        password: '',
        confirmPassword: ''
      }
      this.passwordDialogVisible = true
    },
    
    // 删除管理员
    handleDelete(row) {
      this.$confirm(`确定要删除管理员 "${row.username}" 吗？`, '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          await deleteAdmin(row.id)
          this.$message.success('删除成功')
          this.getList()
        } catch (error) {
          this.$message.error('删除失败')
        }
      })
    },
    
    // 提交表单
    handleSubmit() {
      this.$refs.adminForm.validate(async (valid) => {
        if (valid) {
          this.submitLoading = true
          try {
            const data = {
              username: this.adminForm.username,
              nickname: this.adminForm.nickname
            }
            
            if (!this.isEdit) {
              // 添加管理员
              data.password = this.adminForm.password
              await createAdmin(data)
              this.$message.success('添加成功')
            } else {
              // 编辑管理员
              await updateAdmin(this.adminForm.id, { nickname: data.nickname })
              this.$message.success('更新成功')
            }
            
            this.dialogVisible = false
            this.getList()
          } catch (error) {
            this.$message.error(this.isEdit ? '更新失败' : '添加失败')
          } finally {
            this.submitLoading = false
          }
        }
      })
    },
    
    // 提交密码修改
    handlePasswordSubmit() {
      this.$refs.passwordForm.validate(async (valid) => {
        if (valid) {
          this.passwordSubmitLoading = true
          try {
            await changeAdminPassword(this.passwordForm.id, {
              password: this.passwordForm.password
            })
            this.$message.success('密码修改成功')
            this.passwordDialogVisible = false
          } catch (error) {
            this.$message.error('密码修改失败')
          } finally {
            this.passwordSubmitLoading = false
          }
        }
      })
    },
    
    // 关闭对话框
    handleDialogClose() {
      this.$refs.adminForm.resetFields()
    },
    
    // 关闭密码对话框
    handlePasswordDialogClose() {
      this.$refs.passwordForm.resetFields()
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
.admin-container {
  padding: 20px;
  background-color: #fff;
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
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
</style>