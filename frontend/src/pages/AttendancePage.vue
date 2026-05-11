<template>
  <AppLayout>
    <div class="space-y-6">
      <!-- Cá nhân: Trạng thái & Thao tác -->
      <div class="card">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Trạng thái chấm công cá nhân</h2>
        <div class="flex flex-col sm:flex-row gap-6 items-center">
          <div class="flex-1 p-6 rounded-2xl border-2 text-center transition-all duration-300"
            :class="statusContainerClass">
            <div class="text-4xl mb-2">{{ statusIcon }}</div>
            <p class="font-bold text-gray-800 text-lg">{{ statusText }}</p>
            
            <div v-if="todayRecord?.check_in" class="mt-3 text-sm text-gray-500 space-y-1 bg-white/50 py-2 rounded-xl">
              <p>Giờ vào: <span class="font-mono font-bold text-emerald-600">{{ formatTime(todayRecord.check_in) }}</span></p>
              <p v-if="todayRecord?.check_out">Giờ ra: <span class="font-mono font-bold text-blue-600">{{ formatTime(todayRecord.check_out) }}</span></p>
              <p v-if="todayRecord?.tong_gio">Tổng làm: <span class="font-bold text-indigo-600">{{ Number(todayRecord.tong_gio).toFixed(2) }}h</span></p>
            </div>
          </div>

          <div class="flex flex-col gap-4 w-full sm:w-auto">
            <button @click="doCheckIn" :disabled="!!todayRecord?.check_in || checkLoading"
              class="flex items-center justify-center gap-2 px-10 py-4 rounded-2xl font-bold transition-all active:scale-95 w-full sm:w-56"
              :class="todayRecord?.check_in ? 'bg-gray-100 text-gray-400' : 'bg-emerald-600 text-white shadow-lg shadow-emerald-100 hover:bg-emerald-700'">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 16l-4-4m0 0l4-4m-4 4h14m-5 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h7a3 3 0 013 3v1"/></svg>
              Check-in
            </button>
            <button @click="doCheckOut" :disabled="!todayRecord?.check_in || !!todayRecord?.check_out || checkLoading"
              class="flex items-center justify-center gap-2 px-10 py-4 rounded-2xl font-bold transition-all active:scale-95 w-full sm:w-56"
              :class="(!todayRecord?.check_in || todayRecord?.check_out) ? 'bg-gray-100 text-gray-400' : 'bg-indigo-600 text-white shadow-lg shadow-indigo-100 hover:bg-indigo-700'">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/></svg>
              Check-out
            </button>
          </div>
        </div>
        
        <div v-if="message" :class="messageType === 'error' ? 'bg-red-50 text-red-600 border-red-100' : 'bg-emerald-50 text-emerald-700 border-emerald-100'"
          class="mt-6 px-4 py-3 rounded-xl text-sm border font-medium flex items-center gap-2 animate-fade-in">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
          {{ message }}
        </div>
      </div>

      <!-- Quản trị: Thao tác nhanh -->
      <div v-if="userRole === 'admin'" class="card">
        <h2 class="text-lg font-semibold text-gray-800 mb-4 flex items-center gap-2">
          <span class="p-1.5 bg-indigo-50 text-indigo-600 rounded-lg"><svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/></svg></span>
          Công cụ Quản trị viên
        </h2>
        <div class="flex gap-3 flex-wrap">
          <select v-model="selectedEmpId" class="input-field w-72">
            <option value="">Chọn nhân viên để thực hiện...</option>
            <option v-for="e in employees" :key="e.id" :value="e.id">{{ e.ten_nhan_vien }} ({{ e.ma_nhan_vien }})</option>
          </select>
          <button @click="adminCheckIn" :disabled="!selectedEmpId" class="btn-success">Check-in</button>
          <button @click="adminCheckOut" :disabled="!selectedEmpId" class="btn-primary">Check-out</button>
        </div>
        <p v-if="adminMsg" class="mt-3 text-xs font-bold text-indigo-500 uppercase tracking-wide">{{ adminMsg }}</p>
      </div>

      <!-- Danh sách tổng hợp -->
      <div class="card p-0 overflow-hidden shadow-xl shadow-gray-100">
        <div class="px-6 py-5 border-b border-gray-50 flex flex-col lg:flex-row items-start lg:items-center gap-4 justify-between bg-gray-50/30">
          <h2 class="font-bold text-gray-900 tracking-tight">Giám sát chấm công thời gian thực</h2>
          <div class="flex bg-white p-1 rounded-xl border border-gray-100 shadow-sm">
            <button v-for="tab in tabs" :key="tab.key" @click="activeTab = tab.key"
              class="px-4 py-2 rounded-lg text-xs font-bold uppercase tracking-wider transition-all"
              :class="activeTab === tab.key ? 'bg-indigo-600 text-white shadow-md' : 'text-gray-400 hover:text-gray-600'">
              {{ tab.label }}
              <span class="ml-1 opacity-60">({{ tabCount(tab.key) }})</span>
            </button>
          </div>
        </div>
        
        <div v-if="loadingList" class="flex flex-col items-center justify-center py-20 text-gray-300">
          <svg class="w-10 h-10 animate-spin mb-4" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"/></svg>
          <p class="text-sm font-medium">Đang đồng bộ dữ liệu...</p>
        </div>
        
        <div v-else class="overflow-x-auto">
          <table class="w-full">
            <thead>
              <tr class="bg-white">
                <th class="table-header text-left">Nhân viên</th>
                <th class="table-header text-left">Phòng ban</th>
                <th class="table-header text-center">Ca làm việc</th>
                <th class="table-header text-center">Giờ vào</th>
                <th class="table-header text-center">Giờ ra</th>
                <th class="table-header text-center">Trạng thái</th>
                <th class="table-header text-center">Thời gian</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-50">
              <tr v-if="currentList.length === 0">
                <td colspan="7" class="text-center py-16 text-gray-400 italic">Hiện không có bản ghi nào trong danh mục này</td>
              </tr>
              <tr v-for="r in currentList" :key="r.id || r.ma_nhan_vien" class="hover:bg-indigo-50/30 transition-colors">
                <td class="table-cell">
                  <div class="flex items-center gap-3">
                    <div class="w-8 h-8 bg-gradient-to-br from-indigo-500 to-blue-600 rounded-lg flex items-center justify-center text-white text-[10px] font-black uppercase shadow-sm">
                      {{ (r.ten_nhan_vien || '?')[0] }}
                    </div>
                    <div>
                      <p class="text-sm font-bold text-gray-800">{{ r.ten_nhan_vien }}</p>
                      <p class="text-[10px] text-gray-400 font-mono tracking-tighter">{{ r.ma_nhan_vien }}</p>
                    </div>
                  </div>
                </td>
                <td class="table-cell text-gray-500 font-medium">{{ r.phong_ban || '—' }}</td>
                <td class="table-cell text-center">
                  <div v-if="r.ten_ca" class="inline-block px-2 py-1 bg-gray-50 rounded-lg border border-gray-100">
                    <span class="text-[10px] font-bold text-gray-700 block uppercase">{{ r.ten_ca }}</span>
                    <span class="text-[9px] text-gray-400 font-mono">{{ r.gio_bat_dau?.slice(0, 5) }} - {{ r.gio_ket_thuc?.slice(0, 5) }}</span>
                  </div>
                  <span v-else class="text-[10px] text-gray-300 italic font-medium">Chưa xếp ca</span>
                </td>
                <td class="table-cell text-center font-mono text-emerald-600 font-bold">{{ r.check_in ? formatTime(r.check_in) : '—' }}</td>
                <td class="table-cell text-center font-mono text-indigo-600 font-bold">{{ r.check_out ? formatTime(r.check_out) : '—' }}</td>
                <td class="table-cell text-center">
                  <span v-if="r.check_in" :class="overallStatusBadge(r)" class="px-2.5 py-1 rounded-lg text-[9px] font-black uppercase tracking-widest shadow-sm">
                    {{ overallStatusLabel(r) }}
                  </span>
                  <span v-else class="text-gray-200">—</span>
                </td>
                <td class="table-cell text-center font-black text-indigo-700">{{ r.tong_gio ? Number(r.tong_gio).toFixed(1) + 'h' : '—' }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { attendanceAPI, employeeAPI } from '../services/api'

const user = computed(() => { try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} } })
const userRole = computed(() => user.value.role)
const myEmployeeId = computed(() => user.value.employee_id)

const todayRecord = ref(null)
const checkLoading = ref(false)
const message = ref('')
const messageType = ref('success')
const employees = ref([])
const selectedEmpId = ref('')
const adminMsg = ref('')
const loadingList = ref(false)
const checkedInList = ref([])
const checkedOutList = ref([])
const notCheckedInList = ref([])
const activeTab = ref('all_ci')

const tabs = [
  { key: 'all_ci', label: 'Vào ca' },
  { key: 'all_co', label: 'Tan ca' },
  { key: 'not_ci', label: 'Vắng' },
]

// Computed status helpers
const statusIcon = computed(() => !todayRecord.value?.check_in ? '🕐' : (todayRecord.value?.check_out ? '✅' : '⏰'))
const statusText = computed(() => !todayRecord.value?.check_in ? 'Chưa check-in' : (todayRecord.value?.check_out ? 'Đã hoàn thành' : 'Đang làm việc'))
const statusContainerClass = computed(() => todayRecord.value?.check_in ? (todayRecord.value?.check_out ? 'border-emerald-100 bg-emerald-50' : 'border-indigo-100 bg-indigo-50') : 'border-gray-100 bg-gray-50')

const currentList = computed(() => {
  const map = { 'all_ci': checkedInList.value, 'all_co': checkedOutList.value, 'not_ci': notCheckedInList.value }
  return map[activeTab.value] || []
})

const tabCount = (key) => ({ 'all_ci': checkedInList, 'all_co': checkedOutList, 'not_ci': notCheckedInList }[key].value.length)

function formatTime(dt) {
  if (!dt) return '—'
  return new Date(dt).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
}

function overallStatusLabel(r) {
  if (['late_early', 'late', 'early_out'].includes(r.trang_thai)) return 'Bất thường'
  return r.trang_thai === 'normal' ? 'Đúng giờ' : 'Đang làm'
}

function overallStatusBadge(r) {
  if (['late_early', 'late', 'early_out'].includes(r.trang_thai)) return 'bg-rose-500 text-white'
  if (r.trang_thai === 'normal') return 'bg-emerald-500 text-white'
  return 'bg-blue-100 text-blue-600'
}

function showMsg(msg, type = 'success') {
  message.value = msg; messageType.value = type
  setTimeout(() => message.value = '', 4000)
}

async function doCheckIn() {
  checkLoading.value = true
  try {
    await attendanceAPI.checkIn(myEmployeeId.value)
    showMsg('Check-in thành công! Chúc bạn làm việc vui vẻ. ✨')
    await refreshData()
  } catch (e) {
    showMsg(e.response?.data?.detail || 'Lỗi hệ thống khi check-in', 'error')
  } finally { checkLoading.value = false }
}

async function doCheckOut() {
  checkLoading.value = true
  try {
    await attendanceAPI.checkOut(myEmployeeId.value)
    showMsg('Check-out thành công! Hẹn gặp lại bạn. 👋')
    await refreshData()
  } catch (e) {
    showMsg(e.response?.data?.detail || 'Lỗi hệ thống khi check-out', 'error')
  } finally { checkLoading.value = false }
}

async function adminCheckIn() {
  try {
    await attendanceAPI.checkIn(Number(selectedEmpId.value))
    adminMsg.value = 'Đã check-in thành công cho nhân viên'
    await loadLists()
  } catch (e) { adminMsg.value = e.response?.data?.detail || 'Lỗi' }
}

async function adminCheckOut() {
  try {
    await attendanceAPI.checkOut(Number(selectedEmpId.value))
    adminMsg.value = 'Đã check-out thành công cho nhân viên'
    await loadLists()
  } catch (e) { adminMsg.value = e.response?.data?.detail || 'Lỗi' }
}

async function loadTodayRecord() {
  try {
    const res = await attendanceAPI.today(myEmployeeId.value)
    todayRecord.value = Object.keys(res.data).length ? res.data : null
  } catch { todayRecord.value = null }
}

async function loadLists() {
  loadingList.value = true
  try {
    const [ci, co, nci] = await Promise.all([
      attendanceAPI.checkedIn(),
      attendanceAPI.checkedOut(),
      attendanceAPI.notCheckedIn(),
    ])
    checkedInList.value = ci.data; checkedOutList.value = co.data; notCheckedInList.value = nci.data
  } catch (e) { /* Error handling */ }
  finally { loadingList.value = false }
}

async function refreshData() {
  await Promise.all([loadTodayRecord(), loadLists()])
}

onMounted(async () => {
  await refreshData()
  if (userRole.value === 'admin') {
    const res = await employeeAPI.list({ trang_thai: 'active' })
    employees.value = res.data
  }
})
</script>
