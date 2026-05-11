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

      <!-- Annual Leave Balance (Show when single employee selected) -->
      <div v-if="leaveBalance" class="grid grid-cols-1 md:grid-cols-3 gap-6 animate-in fade-in slide-in-from-top-4 duration-500">
        <div class="card bg-gradient-to-br from-indigo-600 to-blue-700 text-white relative overflow-hidden">
          <div class="absolute -right-4 -bottom-4 w-24 h-24 bg-white/10 rounded-full blur-2xl"></div>
          <div class="relative z-10">
            <p class="text-sm font-medium opacity-80 mb-1">Tổng phép năm chuẩn (Năm nay)</p>
            <div class="flex items-end gap-2">
               <span class="text-4xl font-bold">{{ leaveBalance.total_allowed }}</span>
               <span class="text-lg opacity-80 mb-1">ngày</span>
            </div>
            <p class="text-xs mt-3 opacity-60">* Bao gồm {{ leaveBalance.base_days }} ngày gốc + {{ leaveBalance.seniority_days }} ngày thâm niên</p>
          </div>
        </div>
        <div class="card border-blue-100 bg-blue-50/30">
          <p class="text-sm font-medium text-blue-800 mb-1">Phép đã tích lũy (Tính đến tháng {{ leaveBalance.months_worked }})</p>
          <div class="flex items-end gap-2">
             <span class="text-4xl font-bold text-blue-600">{{ leaveBalance.accrued_days }}</span>
             <span class="text-lg text-blue-400 mb-1">ngày</span>
          </div>
          <p class="text-xs mt-3 text-blue-400 italic">Dựa trên {{ leaveBalance.months_worked }} tháng làm việc thực tế</p>
        </div>
        <div class="card border-amber-100 bg-amber-50/30">
           <p class="text-sm font-medium text-amber-800 mb-1">Thâm niên làm việc</p>
           <div class="flex items-end gap-2 text-amber-600">
              <span class="text-4xl font-bold">{{ Math.floor(leaveBalance.seniority_days * 5) }}</span>
              <span class="text-lg opacity-80 mb-1">+ năm</span>
           </div>
           <p class="text-xs mt-3 text-amber-500">Được cộng thêm {{ leaveBalance.seniority_days }} ngày phép thâm niên</p>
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
          <p class="text-2xl font-bold text-red-600">{{ personalReport.so_lan_di_muon }}</p>
          <p class="text-sm text-gray-500 mt-1">Lần bất thường</p>
        </div>
        <div class="card text-center">
          <p class="text-2xl font-bold text-red-600">{{ personalReport.so_ngay_nghi }}</p>
          <p class="text-sm text-gray-500 mt-1">Ngày nghỉ</p>
        </div>
      </div>

      <!-- History table -->
      <div class="card p-0 overflow-hidden shadow-xl border-gray-100">
        <div class="px-6 py-4 border-b border-gray-100 flex items-center justify-between bg-white">
          <h2 class="font-bold text-gray-800 text-lg">Lịch sử chấm công chi tiết</h2>
          <span class="text-sm font-medium text-gray-400 bg-gray-50 px-3 py-1 rounded-full">{{ history.length }} bản ghi</span>
        </div>
        <div v-if="loading" class="text-center py-20">
          <div class="animate-spin w-10 h-10 border-4 border-blue-600 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p class="text-gray-400 font-medium">Đang tải dữ liệu...</p>
        </div>
        <table v-else class="w-full">
          <thead>
            <tr class="bg-gray-50/50 border-b border-gray-100">
              <th class="table-header text-left">Ngày</th>
              <th class="table-header text-left">Giờ vào/ra</th>
              <th class="table-header text-center">Tổng giờ</th>
              <th class="table-header text-center">Trạng thái</th>
              <th class="table-header text-left">Giải trình & Phê duyệt</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="history.length === 0">
              <td colspan="5" class="text-center py-12 text-gray-400 italic">Không tìm thấy dữ liệu chấm công cho kỳ này</td>
            </tr>
            <tr v-for="r in history" :key="r.id" class="hover:bg-blue-50/30 transition-all border-b border-gray-50 last:border-0">
              <td class="table-cell">
                <div class="font-bold text-gray-700">{{ formatDate(r.ngay) }}</div>
                <div class="text-[10px] uppercase font-bold text-gray-400 tracking-wider">{{ r.ma_nhan_vien }}</div>
              </td>
              <td class="table-cell">
                 <div class="flex items-center gap-2 text-sm">
                    <span class="font-mono text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded">{{ r.check_in ? formatTime(r.check_in) : '—' }}</span>
                    <span class="text-gray-300">→</span>
                    <span class="font-mono text-blue-600 bg-blue-50 px-2 py-0.5 rounded">{{ r.check_out ? formatTime(r.check_out) : '—' }}</span>
                 </div>
              </td>
              <td class="table-cell text-center">
                <div class="font-bold text-indigo-600 text-base">
                  {{ r.tong_gio ? Number(r.tong_gio).toFixed(2) : '0.00' }}
                  <span class="text-[10px] font-medium text-gray-400">h</span>
                </div>
              </td>
              <td class="table-cell text-center">
                <span :class="badgeClass(r.trang_thai)" class="badge text-[11px] font-bold uppercase tracking-tight">{{ statusLabel(r.trang_thai) }}</span>
              </td>
              <td class="table-cell">
                <div v-if="isAbnormal(r.trang_thai)" class="space-y-2">
                  <!-- Giải trình content -->
                  <div v-if="r.giai_trinh" class="bg-amber-50 p-2 rounded-lg border border-amber-100 relative group">
                    <p class="text-xs text-amber-800 font-medium leading-relaxed italic">"{{ r.giai_trinh }}"</p>
                    <div v-if="r.admin_duyet_bat_thuong" class="mt-1 flex items-center gap-1 text-[10px] text-emerald-600 font-bold uppercase">
                       <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>
                       Đã phê duyệt
                    </div>
                    <div v-else class="mt-1 flex items-center gap-1 text-[10px] text-amber-600 font-bold uppercase">
                       <svg class="w-3 h-3 animate-pulse" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/></svg>
                       Chờ phê duyệt
                    </div>
                  </div>
                  
                  <!-- Actions -->
                  <div class="flex gap-2">
                    <button v-if="!r.giai_trinh && r.employee_id === user.employee_id" @click="openExplainModal(r)" class="text-[10px] font-bold text-blue-600 hover:underline">
                      Viết giải trình
                    </button>
                    <button v-if="isAdmin && r.giai_trinh && !r.admin_duyet_bat_thuong" @click="handleApprove(r)" class="text-[10px] font-bold text-emerald-600 hover:underline">
                      Phê duyệt
                    </button>
                  </div>
                </div>
                <div v-else class="text-gray-400 text-[11px] italic">Bản ghi hợp lệ</div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Modal Giải trình -->
    <div v-if="showExplainModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm p-4">
      <div class="bg-white rounded-2xl shadow-2xl w-full max-w-md p-6 animate-in zoom-in duration-200">
        <h3 class="text-xl font-bold text-gray-800 mb-1">Giải trình sự cố</h3>
        <p class="text-xs text-gray-500 mb-4">Ngày: {{ formatDate(selectedRecord.ngay) }} - Lý do: {{ statusLabel(selectedRecord.trang_thai) }}</p>
        <textarea v-model="explanationText" class="input-field min-h-[120px] text-sm" placeholder="Nhập lý do đi muộn / về sớm / lỗi chấm công..."></textarea>
        <div class="flex justify-end gap-3 mt-6">
          <button @click="showExplainModal = false" class="px-4 py-2 text-sm font-bold text-gray-400 hover:text-gray-600">Hủy</button>
          <button @click="submitExplanation" class="btn-primary py-2 px-6 shadow-blue-200 shadow-lg">Gửi giải trình</button>
        </div>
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
const leaveBalance = ref(null)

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
const showExplainModal = ref(false)
const selectedRecord = ref(null)
const explanationText = ref('')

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
  return new Date(d).toLocaleDateString('vi-VN', { weekday: 'short', day: '2-digit', month: '2-digit', year: 'numeric' })
}
function formatTime(dt) {
  if (!dt) return '—'
  return new Date(dt).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
}
function isAbnormal(s) {
  return ['late', 'early_out', 'late_early'].includes(s)
}
function badgeClass(s) {
  const m = { 
    normal: 'bg-emerald-100 text-emerald-700', 
    late: 'bg-amber-100 text-amber-700', 
    early_out: 'bg-orange-100 text-orange-700', 
    late_early: 'bg-red-100 text-red-700' 
  }
  return m[s] || 'bg-gray-100 text-gray-500'
}
function statusLabel(s) {
  return { normal: 'Đúng giờ', late: 'Bất thường', early_out: 'Về sớm', late_early: 'Sai phạm' }[s] || (s || '—')
}

async function loadReport() {
  loading.value = true
  personalReport.value = null
  leaveBalance.value = null
  try {
    const params = {}
    if (filters.value.employee_id) params.employee_id = filters.value.employee_id
    if (filters.value.from_date) params.from_date = filters.value.from_date
    if (filters.value.to_date) params.to_date = filters.value.to_date

    const promises = [
      attendanceAPI.history(params),
      filters.value.employee_id
        ? reportAPI.personal({ ...params, employee_id: filters.value.employee_id })
        : reportAPI.all(params),
    ]
    
    if (filters.value.employee_id) {
       promises.push(employeeAPI.getLeaveBalance(filters.value.employee_id))
    }

    const results = await Promise.all(promises)
    history.value = results[0].data
    
    if (filters.value.employee_id) {
      personalReport.value = results[1].data
      leaveBalance.value = results[2].data
      allReport.value = []
    } else {
      allReport.value = results[1].data
    }
  } catch (e) { console.error(e) }
  finally { loading.value = false }
}

function openExplainModal(record) {
  selectedRecord.value = record
  explanationText.value = ''
  showExplainModal.value = true
}

async function submitExplanation() {
  try {
    await attendanceAPI.explain(selectedRecord.value.id, explanationText.value)
    showExplainModal.value = false
    loadReport()
  } catch (e) { alert('Lỗi gửi giải trình') }
}

async function handleApprove(record) {
  if (!confirm('Xác nhận phê duyệt giải trình này để tính lương cho nhân viên?')) return
  try {
    await attendanceAPI.approveAbnormal(record.id, true)
    loadReport()
  } catch (e) { alert('Lỗi phê duyệt') }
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
    a.download = `Bao_cao_cham_cong_${new Date().getTime()}.xlsx`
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
  
  // Mặc định xem từ đầu tháng đến nay
  filters.value.from_date = `${year}-${month}-01`
  filters.value.to_date = todayStr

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
