<template>
  <div class="inbound">
    <!-- 搜索区域 -->
    <div class="search-area">
      <el-form :model="searchForm" ref="searchForm" :inline="true" class="search-form">
        <el-form-item label="入库编号" prop="inbound_code">
          <el-input v-model="searchForm.inbound_code" placeholder="请输入入库编号" clearable></el-input>
        </el-form-item>
        <el-form-item label="产品名称" prop="product_name">
          <el-input v-model="searchForm.product_name" placeholder="请输入产品名称" clearable></el-input>
        </el-form-item>
        <el-form-item label="供应商" prop="supplier_id">
          <el-select v-model="searchForm.supplier_id" placeholder="请选择供应商" clearable>
            <el-option
              v-for="item in supplierOptions"
              :key="item.value"
              :label="item.label"
              :value="item.value">
            </el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable>
            <el-option label="正常" :value="1"></el-option>
            <el-option label="弃用" :value="2"></el-option>
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
          <el-button type="success" @click="handleAdd">添加入库记录</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 表格区域 -->
    <div class="table-area">
      <el-table :data="tableData" v-loading="loading" border stripe>
        <el-table-column prop="inbound_code" label="入库编号"></el-table-column>
        <el-table-column prop="product_name" label="产品名称"></el-table-column>
        <el-table-column prop="supplier_name" label="供应商"></el-table-column>
        <el-table-column prop="warehouse_name" label="仓库"></el-table-column>
        <el-table-column prop="location_name" label="库位"></el-table-column>
        <el-table-column prop="inbound_quantity" label="入库数量"></el-table-column>
        <el-table-column prop="inbound_time" label="入库时间"></el-table-column>
        <el-table-column prop="status" label="状态">
          <template slot-scope="scope">
            <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
              {{ scope.row.status === 1 ? '正常' : '弃用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" fixed="right">
          <template slot-scope="scope">
            <el-button size="mini" @click="handleDetail(scope.row)">详情</el-button>
            <el-button 
              size="mini" 
              type="danger" 
              @click="handleDeprecate(scope.row)"
              v-if="scope.row.status === 1">
              弃用
            </el-button>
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

    <!-- 添加入库记录对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="800px" @close="handleDialogClose">
      <el-form :model="form" :rules="rules" ref="form" label-width="120px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="产品" prop="product_id">
              <el-select v-model="form.product_id" placeholder="请选择产品" filterable>
                <el-option
                  v-for="item in productOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value">
                </el-option>
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="供应商" prop="supplier_id">
              <el-select v-model="form.supplier_id" placeholder="请选择供应商" filterable>
                <el-option
                  v-for="item in supplierOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value">
                </el-option>
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="仓库" prop="warehouse_id">
              <el-select v-model="form.warehouse_id" placeholder="请选择仓库" @change="handleWarehouseChange">
                <el-option
                  v-for="item in warehouseOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value">
                </el-option>
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="库位" prop="location_id">
              <el-select v-model="form.location_id" placeholder="请选择库位" :disabled="!form.warehouse_id">
                <el-option
                  v-for="item in positionOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value">
                </el-option>
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="入库数量" prop="inbound_quantity">
              <el-input-number v-model="form.inbound_quantity" :min="0" :precision="2" style="width: 100%"></el-input-number>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="入库时间" prop="inbound_time">
              <el-date-picker
                v-model="form.inbound_time"
                type="datetime"
                placeholder="选择入库时间"
                format="yyyy-MM-dd HH:mm:ss"
                value-format="yyyy-MM-dd HH:mm:ss"
                style="width: 100%">
              </el-date-picker>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="入库人" prop="inbound_person">
              <el-input v-model="form.inbound_person" placeholder="请输入入库人"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="入库人联系方式" prop="inbound_person_contact">
              <el-input v-model="form.inbound_person_contact" placeholder="请输入联系方式"></el-input>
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

    <!-- 详情对话框 -->
    <el-dialog title="入库记录详情" :visible.sync="detailDialogVisible" width="800px">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="入库编号">{{ detailData.inbound_code }}</el-descriptions-item>
        <el-descriptions-item label="产品名称">{{ detailData.product_name }}</el-descriptions-item>
        <el-descriptions-item label="供应商">{{ detailData.supplier_name }}</el-descriptions-item>
        <el-descriptions-item label="仓库">{{ detailData.warehouse_name }}</el-descriptions-item>
        <el-descriptions-item label="库位">{{ detailData.location_name }}</el-descriptions-item>
        <el-descriptions-item label="入库数量">{{ detailData.inbound_quantity }}</el-descriptions-item>
        <el-descriptions-item label="作废数量">{{ detailData.waste_quantity }}</el-descriptions-item>
        <el-descriptions-item label="入库时间">{{ detailData.inbound_time }}</el-descriptions-item>
        <el-descriptions-item label="入库人">{{ detailData.inbound_person }}</el-descriptions-item>
        <el-descriptions-item label="入库人联系方式">{{ detailData.inbound_person_contact }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="detailData.status === 1 ? 'success' : 'danger'">
            {{ detailData.status === 1 ? '正常' : '弃用' }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="备注" :span="2">{{ detailData.remark || '无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script>
import { 
  getInboundRecordList, 
  getInboundRecordDetail, 
  createInboundRecord, 
  deprecateInboundRecord,
  getDropdownOptions,
  getPositionOptions
} from '@/api/inbound_record'

export default {
  name: 'Inbound',
  data() {
    return {
      // 搜索表单
      searchForm: {
        inbound_code: '',
        product_name: '',
        supplier_id: '',
        status: ''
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
      // 添加对话框
      dialogVisible: false,
      dialogTitle: '添加入库记录',
      submitLoading: false,
      // 详情对话框
      detailDialogVisible: false,
      detailData: {},
      // 表单数据
      form: {
        product_id: '',
        supplier_id: '',
        warehouse_id: '',
        location_id: '',
        inbound_quantity: 0,
        inbound_time: '',
        inbound_person: '',
        inbound_person_contact: '',
        remark: ''
      },
      // 下拉选项
      productOptions: [],
      supplierOptions: [],
      warehouseOptions: [],
      positionOptions: [],
      // 表单校验规则
      rules: {
        product_id: [{ required: true, message: '请选择产品', trigger: 'change' }],
        supplier_id: [{ required: true, message: '请选择供应商', trigger: 'change' }],
        warehouse_id: [{ required: true, message: '请选择仓库', trigger: 'change' }],
        position_id: [{ required: true, message: '请选择库位', trigger: 'change' }],
        inbound_quantity: [{ required: true, message: '请输入入库数量', trigger: 'blur' }],
        inbound_time: [{ required: true, message: '请选择入库时间', trigger: 'change' }],
        inbound_person: [{ required: true, message: '请输入入库人', trigger: 'blur' }],
        inbound_person_contact: [{ required: true, message: '请输入联系方式', trigger: 'blur' }]
      }
    }
  },
  created() {
    this.fetchList()
    this.fetchOptions()
  },
  methods: {
    // 获取列表数据
    async fetchList() {
      try {
        this.loading = true
        const params = {
          page: this.pagination.page,
          size: this.pagination.size,
          ...this.searchForm
        }
        const res = await getInboundRecordList(params)
        this.tableData = res.data.items
        this.pagination.total = res.data.total
      } catch (error) {
        console.error('获取入库记录列表失败:', error)
        this.$message.error('获取入库记录列表失败')
      } finally {
        this.loading = false
      }
    },
    // 获取下拉选项数据
    async fetchOptions() {
      try {
        const res = await getDropdownOptions()
        this.productOptions = res.data.products.map(item => ({
          value: item.id,
          label: `${item.name}(${item.code})`
        }))
        this.supplierOptions = res.data.suppliers.map(item => ({
          value: item.id,
          label: item.name
        }))
        this.warehouseOptions = res.data.warehouses.map(item => ({
          value: item.id,
          label: `${item.name}(${item.code})`
        }))
      } catch (error) {
        console.error('获取下拉选项失败:', error)
        this.$message.error('获取下拉选项失败')
      }
    },
    // 获取库位选项
    async fetchPositionOptions(warehouseId) {
      try {
        const res = await getPositionOptions(warehouseId)
        this.positionOptions = res.data.map(item => ({
          value: item.id,
          label: `${item.position_name}(${item.position_code})`
        }))
      } catch (error) {
        console.error('获取库位选项失败:', error)
        this.$message.error('获取库位选项失败')
      }
    },
    // 仓库选择改变时获取对应的库位选项
    handleWarehouseChange(warehouseId) {
      this.form.position_id = ''
      this.positionOptions = []
      if (warehouseId) {
        this.fetchPositionOptions(warehouseId)
      }
    },
    // 搜索
    handleSearch() {
      this.pagination.page = 1
      this.fetchList()
    },
    // 重置
    handleReset() {
      this.$refs.searchForm.resetFields()
      this.handleSearch()
    },
    // 添加
    handleAdd() {
      this.dialogTitle = '添加入库记录'
      this.dialogVisible = true
    },
    // 详情
    async handleDetail(row) {
      try {
        const res = await getInboundRecordDetail(row.id)
        this.detailData = res.data
        this.detailDialogVisible = true
      } catch (error) {
        console.error('获取入库记录详情失败:', error)
        this.$message.error('获取入库记录详情失败')
      }
    },
    // 弃用
    handleDeprecate(row) {
      this.$confirm('确认要弃用该入库记录吗？', '提示', {
        type: 'warning'
      }).then(async () => {
        try {
          await deprecateInboundRecord(row.id)
          this.$message.success('弃用成功')
          this.fetchList()
        } catch (error) {
          console.error('弃用入库记录失败:', error)
          this.$message.error('弃用入库记录失败')
        }
      }).catch(() => {})
    },
    // 对话框关闭
    handleDialogClose() {
      this.$refs.form.resetFields()
      this.form = {
        product_id: '',
        supplier_id: '',
        warehouse_id: '',
        position_id: '',
        inbound_quantity: 0,
        inbound_time: '',
        inbound_person: '',
        inbound_person_contact: '',
        remark: ''
      }
    },
    // 提交表单
    handleSubmit() {
      this.$refs.form.validate(async valid => {
        if (valid) {
          try {
            this.submitLoading = true
            await createInboundRecord(this.form)
            this.$message.success('添加成功')
            this.dialogVisible = false
            this.fetchList()
          } catch (error) {
            console.error('添加入库记录失败:', error)
            this.$message.error('添加入库记录失败')
          } finally {
            this.submitLoading = false
          }
        }
      })
    },
    // 分页大小改变
    handleSizeChange(val) {
      this.pagination.size = val
      this.fetchList()
    },
    // 当前页改变
    handleCurrentChange(val) {
      this.pagination.page = val
      this.fetchList()
    }
  }
}
</script>

<style lang="scss" scoped>
/* 入库管理容器 */
.inbound {
  padding: 20px;
  background-color: #fff;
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