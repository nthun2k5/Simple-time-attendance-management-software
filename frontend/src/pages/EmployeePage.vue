<template>
  <AppLayout>
    <!-- Header Actions -->
    <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 mb-6">
      <div class="flex gap-3 flex-wrap">
        <input v-model="search" type="text" placeholder="Tìm kiếm nhân viên..."
          class="input-field w-64" />
        <select v-model="filterDept" class="input-field w-48">
          <option value="">Tất cả phòng ban</option>
          <option v-for="d in departments" :key="d" :value="d">{{ d }}</option>
        </select>
        <select v-model="filterStatus" class="input-field w-40">
          <option value="">Tất cả trạng thái</option>
          <option value="active">Đang làm</option>
          <option value="inactive">Nghỉ việc</option>
        </select>
      </div>
      <button @click="openCreate" id="btn-create-employee" class="btn-primary flex items-center gap-2 whitespace-nowrap">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        Thêm nhân viên
      </button>
    </div>

    <!-- Table -->
    <div class="card p-0 overflow-hidden">
      <div v-if="loading" class="text-center py-12 text-gray-400">Đang tải...</div>
      <div v-else-if="filteredEmployees.length === 0" class="text-center py-12 text-gray-400">Không có nhân viên nào</div>
      <table v-else class="w-full">
        <thead>
          <tr class="border-b border-gray-100">
            <th class="table-header text-left">Mã NV</th>
            <th class="table-header text-left">Tên nhân viên</th>
            <th class="table-header text-left">Email</th>
            <th class="table-header text-left">Phòng ban</th>
            <th class="table-header text-left">Chức vụ</th>
            <th class="table-header text-left">Ca làm</th>
            <th class="table-header text-left">Ngày vào làm</th>
            <th class="table-header text-left">Trạng thái</th>
            <th class="table-header text-right">Thao tác</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="emp in filteredEmployees" :key="emp.id" class="hover:bg-gray-50 transition-colors">
            <td class="table-cell font-mono text-blue-600 font-medium">{{ emp.ma_nhan_vien }}</td>
            <td class="table-cell">
              <div class="flex items-center gap-3">
                <div class="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center text-blue-700 font-semibold text-sm flex-shrink-0">
                  {{ emp.ten_nhan_vien?.[0]?.toUpperCase() }}
                </div>
                <span class="font-medium text-gray-800">{{ emp.ten_nhan_vien }}</span>
              </div>
            </td>
            <td class="table-cell text-gray-500">{{ emp.email }}</td>
            <td class="table-cell">{{ emp.phong_ban || '—' }}</td>
            <td class="table-cell">{{ emp.chuc_vu || '—' }}</td>
            <td class="table-cell">
              <span v-if="emp.ten_ca" class="inline-flex items-center gap-1 text-sm text-indigo-700 bg-indigo-50 px-2 py-0.5 rounded-full font-medium">
                <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
                </svg>
                {{ emp.ten_ca }}
              </span>
              <span v-else class="text-gray-400 text-sm">—</span>
            </td>
            <td class="table-cell text-gray-500">{{ formatDate(emp.ngay_tao) }}</td>
            <td class="table-cell">
              <span :class="emp.trang_thai === 'active' ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-500'" class="badge">
                {{ emp.trang_thai === 'active' ? 'Đang làm' : 'Nghỉ việc' }}
              </span>
            </td>
            <td class="table-cell text-right">
              <div class="flex justify-end gap-2">
                <button @click="openEdit(emp)" class="text-blue-600 hover:text-blue-800 transition-colors p-1" title="Sửa">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                  </svg>
                </button>
                <!-- Ẩn nút xóa nếu là admin -->
                <button v-if="!emp.is_admin" @click="confirmDelete(emp)" class="text-red-500 hover:text-red-700 transition-colors p-1" title="Xóa">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                  </svg>
                </button>
                <span v-else class="inline-flex items-center text-xs text-amber-600 bg-amber-50 px-2 py-1 rounded-full font-medium" title="Tài khoản quản trị - không thể xóa">
                  🛡 Admin
                </span>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal Create/Edit -->
    <div v-if="showModal" class="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-2xl shadow-2xl w-full max-w-lg">
        <div class="px-6 py-4 border-b border-gray-100 flex items-center justify-between">
          <h3 class="text-lg font-semibold text-gray-800">{{ isEdit ? 'Cập nhật nhân viên' : 'Thêm nhân viên mới' }}</h3>
          <button @click="showModal = false" class="text-gray-400 hover:text-gray-600 transition-colors">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>
        <div class="p-6 space-y-4">
          <div v-if="modalError" class="bg-red-50 text-red-600 text-sm px-4 py-2 rounded-lg border border-red-100">{{ modalError }}</div>
          <div class="grid grid-cols-2 gap-4">
            <!-- Mã NV: chỉ hiện khi sửa (readonly), khi tạo mới backend tự sinh -->
            <div v-if="isEdit">
              <label class="block text-sm font-medium text-gray-700 mb-1">Mã nhân viên</label>
              <input :value="form.ma_nhan_vien" disabled type="text" class="input-field bg-gray-50 text-gray-400 cursor-not-allowed" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Tên nhân viên <span class="text-red-500">*</span></label>
              <input v-model="form.ten_nhan_vien" type="text" class="input-field" placeholder="Nguyễn Văn A" />
            </div>
            <div class="col-span-2">
              <label class="block text-sm font-medium text-gray-700 mb-1">Email <span class="text-red-500">*</span></label>
              <input v-model="form.email" type="email" class="input-field" placeholder="nhanvien@company.com" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Phòng ban</label>
              <select v-model="form.department_id" class="input-field">
                <option :value="null">-- Chọn phòng ban --</option>
                <option v-for="d in departments" :key="d.id" :value="d.id">{{ d.ten_phong_ban }}</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Chức vụ</label>
              <input v-model="form.chuc_vu" type="text" class="input-field" placeholder="VD: Nhân viên" />
            </div>
            <!-- Ca làm: bắt buộc chọn 1 ca -->
            <div class="col-span-2">
              <label class="block text-sm font-medium text-gray-700 mb-1">
                Ca làm <span class="text-red-500">*</span>
              </label>
              <select v-model="form.shift_id" class="input-field">
                <option :value="null">-- Chọn ca làm --</option>
                <option v-for="s in shifts" :key="s.id" :value="s.id">
                  {{ s.ten_ca }} ({{ s.gio_bat_dau }} – {{ s.gio_ket_thuc }})
                </option>
              </select>
            </div>
            <div v-if="isEdit" class="col-span-2">
              <label class="block text-sm font-medium text-gray-700 mb-1">Trạng thái</label>
              <select v-model="form.trang_thai" class="input-field">
                <option value="active">Đang làm</option>
                <option value="inactive">Nghỉ việc</option>
              </select>
            </div>
          </div>
        </div>
        <div class="px-6 py-4 border-t border-gray-100 flex justify-end gap-3">
          <button @click="showModal = false" class="btn-secondary">Hủy</button>
          <button @click="saveEmployee" :disabled="saving" class="btn-primary">
            {{ saving ? 'Đang lưu...' : (isEdit ? 'Cập nhật' : 'Thêm mới') }}
          </button>
        </div>
      </div>
    </div>

    <!-- Delete confirm -->
    <div v-if="deleteTarget" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-2xl shadow-2xl max-w-sm w-full p-6 text-center">
        <div class="w-12 h-12 bg-red-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-6 h-6 text-red-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/>
          </svg>
        </div>
        <h3 class="font-semibold text-gray-800 mb-2">Xác nhận xóa</h3>
        <p class="text-gray-500 text-sm mb-6">Bạn có chắc muốn xóa nhân viên <strong>{{ deleteTarget.ten_nhan_vien }}</strong>?</p>
        <div class="flex gap-3">
          <button @click="deleteTarget = null" class="flex-1 btn-secondary">Hủy</button>
          <button @click="doDelete" class="flex-1 btn-danger">Xóa</button>
        </div>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import AppLayout from '../components/AppLayout.vue'

function formatDate(val) {
  if (!val) return '—'
  const d = new Date(val)
  return d.toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit', year: 'numeric' })
}
import { employeeAPI, shiftAPI, departmentAPI } from '../services/api'

const employees = ref([])
const departments = ref([])
const shifts = ref([])
const loading = ref(false)
const search = ref('')
const filterDept = ref('')
const filterStatus = ref('')
const showModal = ref(false)
const isEdit = ref(false)
const saving = ref(false)
const modalError = ref('')
const deleteTarget = ref(null)
const editId = ref(null)

const defaultForm = () => ({
  ten_nhan_vien: '',
  email: '',
  department_id: null,
  chuc_vu: '',
  trang_thai: 'active',
  shift_id: null,
})
const form = ref(defaultForm())

const filteredEmployees = computed(() => {
  return employees.value.filter(e => {
    const s = search.value.toLowerCase()
    const matchSearch = !s || e.ten_nhan_vien?.toLowerCase().includes(s) || e.ma_nhan_vien?.toLowerCase().includes(s) || e.email?.toLowerCase().includes(s)
    const matchDept = !filterDept.value || e.department_id === filterDept.value
    const matchStatus = !filterStatus.value || e.trang_thai === filterStatus.value
    return matchSearch && matchDept && matchStatus
  })
})

async function loadData() {
  loading.value = true
  try {
    const [empRes, deptRes, shiftRes] = await Promise.all([
      employeeAPI.list(),
      departmentAPI.list(),
      shiftAPI.list(),
    ])
    employees.value = empRes.data
    departments.value = deptRes.data || []
    shifts.value = shiftRes.data || []
  } catch (e) { console.error(e) }
  finally { loading.value = false }
}

function openCreate() {
  form.value = defaultForm()
  isEdit.value = false
  modalError.value = ''
  showModal.value = true
}

function openEdit(emp) {
  form.value = {
    ma_nhan_vien: emp.ma_nhan_vien,
    ten_nhan_vien: emp.ten_nhan_vien,
    email: emp.email,
    department_id: emp.department_id || null,
    chuc_vu: emp.chuc_vu,
    trang_thai: emp.trang_thai,
    shift_id: emp.shift_id || null,
  }
  isEdit.value = true
  editId.value = emp.id
  modalError.value = ''
  showModal.value = true
}

function confirmDelete(emp) { deleteTarget.value = emp }

async function doDelete() {
  try {
    await employeeAPI.delete(deleteTarget.value.id)
    deleteTarget.value = null
    await loadData()
  } catch (e) { alert(e.response?.data?.detail || 'Lỗi khi xóa') }
}

async function saveEmployee() {
  modalError.value = ''
  if (!form.value.shift_id) {
    modalError.value = 'Vui lòng chọn ca làm việc cho nhân viên'
    return
  }
  saving.value = true
  try {
    if (isEdit.value) {
      await employeeAPI.update(editId.value, form.value)
    } else {
      await employeeAPI.create(form.value)
    }
    showModal.value = false
    await loadData()
  } catch (e) {
    modalError.value = e.response?.data?.detail || 'Lỗi khi lưu'
  } finally {
    saving.value = false
  }
}

onMounted(loadData)
</script>
