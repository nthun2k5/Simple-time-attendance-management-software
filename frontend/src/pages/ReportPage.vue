<template>
  <AppLayout>
    <div class="space-y-6">
      <!-- Filters -->
      <div class="card flex flex-col sm:flex-row gap-4 items-end">
        <div v-if="isAdmin" class="flex-1 relative">
          <label class="block text-sm font-medium text-gray-700 mb-1">Nhân viên</label>
          <input
            type="text"
            v-model="empSearchText"
            @focus="empDropdownOpen = true"
            @blur="hideEmpDropdown"
            class="input-field placeholder-gray-400"
            placeholder="Gõ tên hoặc mã NV..."
          />
          <div v-if="empDropdownOpen" class="absolute z-10 w-full mt-1 bg-white border border-gray-200 rounded-xl shadow-xl max-h-64 overflow-y-auto">
            <div @click="selectEmp(null)" class="px-4 py-2.5 hover:bg-blue-50 cursor-pointer text-sm text-gray-700 sticky top-0 bg-white font-medium">
              Tất cả nhân viên
            </div>
            <div v-for="e in filteredEmps" :key="e.id" @click="selectEmp(e)" class="px-4 py-2 hover:bg-gray-50 cursor-pointer border-t border-gray-100 flex justify-between items-center">
              <span class="text-sm font-medium text-gray-700">{{ e.ten_nhan_vien }}</span>
              <span class="text-xs font-mono text-gray-400 bg-gray-100 px-1.5 py-0.5 rounded">{{ e.ma_nhan_vien }}</span>
            </div>
            <div v-if="filteredEmps.length === 0" class="px-4 py-3 text-sm text-gray-400 text-center">
              Không tìm thấy nhân viên
            </div>
          </div>
        </div>
        <div v-else class="flex-1">
          <label class="block text-sm font-medium text-gray-700 mb-1">Nhân viên</label>
          <div class="px-4 py-2.5 bg-gray-100 rounded-xl text-gray-600 text-sm font-medium border border-gray-200">
            {{ user.ten_nhan_vien }} ({{ user.ma_nhan_vien }})
          </div>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Từ ngày</label>
          <input v-model="filters.from_date" type="date" class="input-field" />
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Đến ngày</label>
          <input v-model="filters.to_date" type="date" class="input-field" />
        </div>
        <div class="flex gap-2">
          <button @click="loadReport" class="btn-primary flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
            Xem báo cáo
          </button>
          <button @click="exportExcel" :disabled="exporting" class="btn-secondary flex items-center gap-2 whitespace-nowrap">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"/></svg>
            {{ exporting ? 'Đang xuất...' : 'Xuất Excel' }}
          </button>
        </div>
      </div>

      <!-- Summary cards (show when personal report) -->
      <div v-if="personalReport" class="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div class="card text-center">
          <p class="text-2xl font-bold text-blue-600">{{ personalReport.tong_ngay_lam }}</p>
          <p class="text-sm text-gray-500 mt-1">Ngày đi làm</p>
        </div>
        <div class="card text-center">
          <p class="text-2xl font-bold text-green-600">{{ Number(personalReport.tong_gio_lam).toFixed(1) }}h</p>
          <p class="text-sm text-gray-500 mt-1">Tổng giờ làm</p>
        </div>
        <div class="card text-center">
          <p class="text-2xl font-bold text-yellow-600">{{ personalReport.so_lan_di_muon }}</p>
          <p class="text-sm text-gray-500 mt-1">Lần đi muộn</p>
        </div>
        <div class="card text-center">
          <p class="text-2xl font-bold text-red-600">{{ personalReport.so_ngay_nghi }}</p>
          <p class="text-sm text-gray-500 mt-1">Ngày nghỉ</p>
        </div>
      </div>

      <!-- All employees summary table (Admin only) -->
      <div v-if="isAdmin && !filters.employee_id && allReport.length > 0" class="card p-0 overflow-hidden">
        <div class="px-6 py-4 border-b border-gray-100">
          <h2 class="font-semibold text-gray-800">Tổng hợp theo nhân viên</h2>
        </div>
        <table class="w-full">
          <thead>
            <tr class="border-b border-gray-100">
              <th class="table-header text-left">Nhân viên</th>
              <th class="table-header text-left">Phòng ban</th>
              <th class="table-header text-center">Ngày làm</th>
              <th class="table-header text-center">Tổng giờ</th>
              <th class="table-header text-center">Đi muộn</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="r in allReport" :key="r.employee_id" class="hover:bg-gray-50 transition-colors">
              <td class="table-cell">
                <div class="flex items-center gap-2">
                  <div class="w-7 h-7 bg-blue-100 rounded-full flex items-center justify-center text-blue-700 text-xs font-bold">
                    {{ r.ten_nhan_vien?.[0]?.toUpperCase() }}
                  </div>
                  <div>
                    <p class="text-sm font-medium text-gray-800">{{ r.ten_nhan_vien }}</p>
                    <p class="text-xs text-gray-400 font-mono">{{ r.ma_nhan_vien }}</p>
                  </div>
                </div>
              </td>
              <td class="table-cell text-gray-500">{{ r.phong_ban || '—' }}</td>
              <td class="table-cell text-center font-semibold text-blue-600">{{ r.tong_ngay_lam }}</td>
              <td class="table-cell text-center font-semibold text-green-600">{{ Number(r.tong_gio_lam).toFixed(1) }}h</td>
              <td class="table-cell text-center">
                <span :class="r.so_lan_di_muon > 0 ? 'bg-yellow-100 text-yellow-700' : 'bg-gray-100 text-gray-500'" class="badge">
                  {{ r.so_lan_di_muon }} lần
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- History table -->
      <div class="card p-0 overflow-hidden">
        <div class="px-6 py-4 border-b border-gray-100 flex items-center justify-between">
          <h2 class="font-semibold text-gray-800">Lịch sử chấm công</h2>
          <span class="text-sm text-gray-500">{{ history.length }} bản ghi</span>
        </div>
        <div v-if="loading" class="text-center py-10 text-gray-400">Đang tải...</div>
        <table v-else class="w-full">
          <thead>
            <tr class="border-b border-gray-100">
              <th class="table-header text-left">Ngày</th>
              <th class="table-header text-left">Nhân viên</th>
              <th class="table-header text-center">Giờ vào</th>
              <th class="table-header text-center">Giờ ra</th>
              <th class="table-header text-center">Tổng giờ</th>
              <th class="table-header text-center">Trạng thái</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="history.length === 0">
              <td colspan="6" class="text-center py-8 text-gray-400 text-sm">Không có dữ liệu</td>
            </tr>
            <tr v-for="r in history" :key="r.id" class="hover:bg-gray-50 transition-colors">
              <td class="table-cell font-medium">{{ formatDate(r.ngay) }}</td>
              <td class="table-cell">
                <p class="font-medium text-gray-800 text-sm">{{ r.ten_nhan_vien }}</p>
                <p class="text-xs text-gray-400 font-mono">{{ r.ma_nhan_vien }}</p>
              </td>
              <td class="table-cell text-center font-mono text-green-600">{{ r.check_in ? formatTime(r.check_in) : '—' }}</td>
              <td class="table-cell text-center font-mono text-blue-600">{{ r.check_out ? formatTime(r.check_out) : '—' }}</td>
              <td class="table-cell text-center font-semibold text-purple-600">
                {{ r.tong_gio ? Number(r.tong_gio).toFixed(2) + 'h' : '—' }}
              </td>
              <td class="table-cell text-center">
                <span :class="badgeClass(r.trang_thai)" class="badge">{{ statusLabel(r.trang_thai) }}</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, watch, computed, onMounted } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { reportAPI, attendanceAPI, employeeAPI } from '../services/api'

const employees = ref([])
const loading = ref(false)
const exporting = ref(false)
const history = ref([])
const allReport = ref([])
const personalReport = ref(null)

const user = computed(() => {
  try { return JSON.parse(localStorage.getItem('user') || '{}') }
  catch { return {} }
})
const isAdmin = computed(() => user.value.role === 'admin')

const filters = ref({
  employee_id: '',
  from_date: '',
  to_date: '',
})

const empSearchText = ref('')
const empDropdownOpen = ref(false)

const filteredEmps = computed(() => {
  const t = empSearchText.value.toLowerCase()
  if (!t) return employees.value
  return employees.value.filter(e => 
    e.ten_nhan_vien.toLowerCase().includes(t) || 
    (e.ma_nhan_vien && e.ma_nhan_vien.toLowerCase().includes(t))
  )
})

watch(empSearchText, (val) => {
  if (!val) filters.value.employee_id = ''
})

function hideEmpDropdown() {
  setTimeout(() => empDropdownOpen.value = false, 200)
}

function selectEmp(e) {
  if (!e) {
    empSearchText.value = ''
    filters.value.employee_id = ''
  } else {
    empSearchText.value = e.ten_nhan_vien
    filters.value.employee_id = e.id
  }
}

function formatDate(d) {
  if (!d) return '—'
  return new Date(d).toLocaleDateString('vi-VN')
}
function formatTime(dt) {
  if (!dt) return '—'
  return new Date(dt).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
}
function badgeClass(s) {
  const m = { normal: 'bg-green-100 text-green-700', late: 'bg-yellow-100 text-yellow-700', early_out: 'bg-orange-100 text-orange-700', late_early: 'bg-red-100 text-red-700' }
  return m[s] || 'bg-gray-100 text-gray-500'
}
function statusLabel(s) {
  return { normal: 'Đúng giờ', late: 'Muộn', early_out: 'Về sớm', late_early: 'Muộn & về sớm' }[s] || (s || '—')
}

async function loadReport() {
  loading.value = true
  personalReport.value = null
  try {
    const params = {}
    if (filters.value.employee_id) params.employee_id = filters.value.employee_id
    if (filters.value.from_date) params.from_date = filters.value.from_date
    if (filters.value.to_date) params.to_date = filters.value.to_date

    const [histRes, rptRes] = await Promise.all([
      attendanceAPI.history(params),
      filters.value.employee_id
        ? reportAPI.personal({ ...params, employee_id: filters.value.employee_id })
        : reportAPI.all(params),
    ])
    history.value = histRes.data
    if (filters.value.employee_id) {
      personalReport.value = rptRes.data
      allReport.value = []
    } else {
      allReport.value = rptRes.data
    }
  } catch (e) { console.error(e) }
  finally { loading.value = false }
}

async function exportExcel() {
  exporting.value = true
  try {
    const params = {}
    if (filters.value.employee_id) params.employee_id = filters.value.employee_id
    if (filters.value.from_date) params.from_date = filters.value.from_date
    if (filters.value.to_date) params.to_date = filters.value.to_date
    const res = await attendanceAPI.exportExcel(params)
    const url = window.URL.createObjectURL(new Blob([res.data]))
    const a = document.createElement('a')
    a.href = url
    a.download = 'cham_cong.xlsx'
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (e) { alert('Lỗi xuất Excel') }
  finally { exporting.value = false }
}

onMounted(async () => {
  const now = new Date()
  const year = now.getFullYear()
  const month = String(now.getMonth() + 1).padStart(2, '0')
  const day = String(now.getDate()).padStart(2, '0')
  const todayStr = `${year}-${month}-${day}`
  filters.value.from_date = todayStr
  filters.value.to_date = todayStr

  // Khoá nhân viên nếu là user
  if (!isAdmin.value) {
    filters.value.employee_id = user.value.employee_id
  }

  if (isAdmin.value) {
    const empRes = await employeeAPI.list()
    employees.value = empRes.data
  }
  
  await loadReport()
})
</script>
