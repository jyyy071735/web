<!-- 出库管理页面 -->
<template>
  <div class="app-container">
    <!-- 搜索表单 -->
    <el-form :model="queryParams" ref="queryForm" :inline="true" class="search-form">
      <el-form-item label="出库编号" prop="outbound_code">
        <el-input v-model="queryParams.outbound_code" placeholder="请输入出库编号" clearable />
      </el-form-item>
      <el-form-item label="产品" prop="product_id">
        <el-select v-model="queryParams.product_id" placeholder="请选择产品" clearable>
          <el-option
            v-for="item in productList"
            :key="item.id"
            :label="item.product_name"
            :value="item.id.toString()"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="客户" prop="customer_id">
        <el-select v-model="queryParams.customer_id" placeholder="请选择客户" clearable>
          <el-option
            v-for="item in customerList"
            :key="item.id"
            :label="item.customer_name"
            :value="item.id.toString()"
          />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" icon="el-icon-search" @click="handleQuery">搜索</el-button>
        <el-button icon="el-icon-refresh" @click="resetQuery">重置</el-button>
        <el-button type="success" icon="el-icon-plus" @click="handleAdd">新增</el-button>
      </el-form-item>
    </el-form>

    <!-- 数据表格 -->
    <el-table v-loading="loading" :data="tableData" border>
      <el-table-column label="出库编号" prop="outbound_code" align="center" />
      <el-table-column label="产品名称" prop="product_name" align="center" />
      <el-table-column label="客户名称" prop="customer_name" align="center" />
      <el-table-column label="出库数量" prop="outbound_quantity" align="center" />
      <el-table-column label="出库时间" align="center">
        <template slot-scope="scope">
          {{ scope.row.outbound_time }}
        </template>
      </el-table-column>
      <el-table-column label="状态" align="center">
        <template slot-scope="scope">
          <el-tag :type="scope.row.status === 1 ? 'success' : 'info'">
            {{ scope.row.status === 1 ? '正常' : '已弃用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" align="center">
        <template slot-scope="scope">
          <el-button type="text" @click="handleDetail(scope.row)">查看</el-button>
          <el-button
            v-if="scope.row.status === 1"
            type="text"
            @click="handleDiscard(scope.row)"
          >弃用</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 分页 -->
     <div class="pagination-area">
 <pagination
      v-show="total > 0"
      :total="total"
      :page.sync="queryParams.page"
      :limit.sync="queryParams.page_size"
      @pagination="getList"
    />
     </div>
   

    <!-- 添加/查看对话框 -->
    <el-dialog :title="dialogType === 'add' ? '新增出库记录' : '出库记录详情'"
      :visible.sync="dialogVisible"
      width="70%"
      :close-on-click-modal="false"
      :close-on-press-escape="false">
      <el-form ref="form" :model="form" :rules="rules" label-width="100px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="产品" prop="product_id">
              <el-select v-model="form.product_id" placeholder="请选择产品" style="width: 100%"
                :disabled="dialogType === 'detail'">
                <el-option
                  v-for="item in productList"
                  :key="item.id"
                  :label="item.product_name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="客户" prop="customer_id">
              <el-select v-model="form.customer_id" placeholder="请选择客户" style="width: 100%"
                :disabled="dialogType === 'detail'">
                <el-option
                  v-for="item in customerList"
                  :key="item.id"
                  :label="item.customer_name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="仓库" prop="warehouse_id">
              <el-select v-model="form.warehouse_id" placeholder="请选择仓库" style="width: 100%"
                :disabled="dialogType === 'detail'" @change="handleWarehouseChange">
                <el-option
                  v-for="item in warehouseList"
                  :key="item.id"
                  :label="item.warehouse_name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="库位" prop="location_id">
              <el-select v-model="form.location_id" placeholder="请选择库位" style="width: 100%"
                :disabled="dialogType === 'detail'">
                <el-option
                  v-for="item in locationList"
                  :key="item.id"
                  :label="item.position_name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="出库数量" prop="outbound_quantity">
              <el-input-number v-model="form.outbound_quantity" :min="1" style="width: 100%"
                :disabled="dialogType === 'detail'" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="出库时间" prop="outbound_time">
              <el-date-picker
                v-model="form.outbound_time"
                type="datetime"
                placeholder="请选择出库时间"
                style="width: 100%"
                :disabled="dialogType === 'detail'"
              />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="出库人" prop="outbound_person">
              <el-input v-model="form.outbound_person" placeholder="请输入出库人" style="width: 100%"
                :disabled="dialogType === 'detail'" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="联系方式" prop="outbound_person_contact">
              <el-input v-model="form.outbound_person_contact" placeholder="请输入联系方式" style="width: 100%"
                :disabled="dialogType === 'detail'" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="收货人" prop="customer_receiver">
              <el-input v-model="form.customer_receiver" placeholder="请输入收货人" style="width: 100%"
                :disabled="dialogType === 'detail'" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="收货电话" prop="customer_receiver_phone">
              <el-input v-model="form.customer_receiver_phone" placeholder="请输入收货电话" style="width: 100%"
                :disabled="dialogType === 'detail'" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="备注" prop="remarks">
          <el-input type="textarea" v-model="form.remarks" placeholder="请输入备注" :rows="3"
            :disabled="dialogType === 'detail'" />
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取 消</el-button>
        <el-button type="primary" @click="submitForm" v-if="dialogType === 'add'">确 定</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { getOutboundRecordList, createOutboundRecord, getOutboundRecordDetail, updateOutboundRecord } from '@/api/outbound-record'
import { getProductList } from '@/api/product'
import { getCustomerList } from '@/api/customer'
import { getWarehouseList } from '@/api/warehouse'
import { getWarehousePositionList } from '@/api/warehouse-position'
import Pagination from '@/components/Pagination'

export default {
  name: 'Outbound',
  components: { Pagination },
  data() {
    return {
      // 遮罩层
      loading: false,
      // 总条数
      total: 0,
      // 表格数据
      tableData: [],
      // 查询参数
      queryParams: {
        page: 1,
        page_size: 10,
        outbound_code: undefined,
        product_id: undefined,
        customer_id: undefined
      },
      // 产品列表
      productList: [],
      // 客户列表
      customerList: [],
      // 仓库列表
      warehouseList: [],
      // 库位列表
      locationList: [],
      // 对话框类型（add/detail）
      dialogType: 'add',
      // 对话框显示
      dialogVisible: false,
      // 表单参数
      form: {
        product_id: undefined,
        customer_id: undefined,
        warehouse_id: undefined,
        location_id: undefined,
        outbound_quantity: 1,
        outbound_time: undefined,
        outbound_person: undefined,
        outbound_person_contact: undefined,
        customer_receiver: undefined,
        customer_receiver_phone: undefined,
        remarks: undefined,
        status: 1
      },
      // 表单校验
      rules: {
        product_id: [{ required: true, message: '请选择产品', trigger: 'change' }],
        customer_id: [{ required: true, message: '请选择客户', trigger: 'change' }],
        warehouse_id: [{ required: true, message: '请选择仓库', trigger: 'change' }],
        location_id: [{ required: true, message: '请选择库位', trigger: 'change' }],
        outbound_quantity: [{ required: true, message: '请输入出库数量', trigger: 'blur' }],
        outbound_time: [{ required: true, message: '请选择出库时间', trigger: 'change' }],
        outbound_person: [{ required: true, message: '请输入出库人', trigger: 'blur' }],
        outbound_person_contact: [{ required: true, message: '请输入联系方式', trigger: 'blur' }],
        customer_receiver: [{ required: true, message: '请输入收货人', trigger: 'blur' }],
        customer_receiver_phone: [{ required: true, message: '请输入收货电话', trigger: 'blur' }]
      }
    }
  },
  created() {
    this.getList()
    this.getProductList()
    this.getCustomerList()
    this.getWarehouseList()
  },
  methods: {
    /** 查询出库记录列表 */
    async getList() {
      this.loading = true
      try {
        const response = await getOutboundRecordList(this.queryParams)
        this.tableData = response.data.items
        this.total = response.data.total
      } catch (error) {
        console.error('获取出库记录列表失败:', error)
      }
      this.loading = false
    },
    /** 查询产品列表 */
    async getProductList() {
      try {
        const response = await getProductList({ page: 1, page_size: 1000 })
        this.productList = response.data.items
      } catch (error) {
        console.error('获取产品列表失败:', error)
      }
    },
    /** 查询客户列表 */
    async getCustomerList() {
      try {
        const response = await getCustomerList({ page: 1, page_size: 1000 })
        this.customerList = response.data.items
      } catch (error) {
        console.error('获取客户列表失败:', error)
      }
    },
    /** 查询仓库列表 */
    async getWarehouseList() {
      try {
        const response = await getWarehouseList({ page: 1, page_size: 1000 })
        this.warehouseList = response.data
      } catch (error) {
        console.error('获取仓库列表失败:', error)
      }
    },
    /** 查询库位列表 */
    async getLocationList(warehouseId) {
      try {
        const response = await getWarehousePositionList({
          page: 1,
          page_size: 100,
          warehouse_id: warehouseId
        })
        this.locationList = response.data.items
      } catch (error) {
        console.error('获取库位列表失败:', error)
      }
    },
    /** 搜索按钮操作 */
    handleQuery() {
      this.queryParams.page = 1
      this.getList()
    },
    /** 重置按钮操作 */
    resetQuery() {
      this.$refs.queryForm.resetFields()
      this.handleQuery()
    },
    /** 新增按钮操作 */
    handleAdd() {
      this.dialogType = 'add'
      this.form = {
        product_id: undefined,
        customer_id: undefined,
        warehouse_id: undefined,
        location_id: undefined,
        outbound_quantity: 1,
        outbound_time: new Date(),
        outbound_person: undefined,
        outbound_person_contact: undefined,
        customer_receiver: undefined,
        customer_receiver_phone: undefined,
        remarks: undefined,
        status: 1
      }
      this.dialogVisible = true
      this.$nextTick(() => {
        this.$refs.form && this.$refs.form.clearValidate()
      })
    },
    /** 查看按钮操作 */
    async handleDetail(row) {
      this.dialogType = 'detail'
      try {
        const response = await getOutboundRecordDetail(row.id)
        this.form = response.data
        if (this.form.warehouse_id) {
          await this.getLocationList(this.form.warehouse_id)
        }
        this.dialogVisible = true
      } catch (error) {
        console.error('获取出库记录详情失败:', error)
      }
    },
    /** 弃用按钮操作 */
    handleDiscard(row) {
      this.$confirm('是否确认弃用该出库记录?', '警告', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(async () => {
        try {
          await updateOutboundRecord(row.id, { status: 2 })
          this.$message.success('弃用成功')
          this.getList()
        } catch (error) {
          console.error('弃用出库记录失败:', error)
        }
      }).catch(() => {})
    },
    /** 仓库选择改变事件 */
    handleWarehouseChange(warehouseId) {
      this.form.location_id = undefined
      if (warehouseId) {
        this.getLocationList(warehouseId)
      } else {
        this.locationList = []
      }
    },
    /** 表单提交 */
    submitForm() {
      this.$refs.form.validate(async valid => {
        if (valid) {
          try {
            await createOutboundRecord(this.form)
            this.$message.success('新增成功')
            this.dialogVisible = false
            this.getList()
          } catch (error) {
            console.error('新增出库记录失败:', error)
          }
        }
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.app-container {
  padding: 20px;
  background: #fff;
  .search-form {
    margin-bottom: 20px;
  }

  .el-table {
    margin-bottom: 20px;
  }
  /* 分页区域 */
.pagination-area {
  background: white;
  padding: 20px;
  border-radius: 4px;
  text-align: right;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}
}
</style>