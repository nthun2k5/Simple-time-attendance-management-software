<template>
  <AppLayout>
    <div class="space-y-6">
      <!-- My check-in status -->
      <div class="card">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Trạng thái hôm nay của tôi</h2>
        <div class="flex flex-col sm:flex-row gap-4 items-center">
          <!-- Status indicator -->
          <div class="flex-1 p-4 rounded-xl border-2 text-center"
            :class="todayRecord?.check_in ? (todayRecord?.check_out ? 'border-green-200 bg-green-50' : 'border-blue-200 bg-blue-50') : 'border-gray-200 bg-gray-50'">
            <div class="text-3xl mb-2">
              {{ !todayRecord?.check_in ? '🕐' : (todayRecord?.check_out ? '✅' : '⏰') }}
            </div>
            <p class="font-semibold text-gray-700">
              {{ !todayRecord?.check_in ? 'Chưa check-in' : (todayRecord?.check_out ? 'Đã hoàn thành' : 'Đang làm việc') }}
            </p>
            <div v-if="todayRecord?.check_in" class="mt-2 text-sm text-gray-500 space-y-1">
              <p>Giờ vào: <span class="font-mono font-semibold text-green-600">{{ formatTime(todayRecord.check_in) }}</span></p>
              <p v-if="todayRecord?.check_out">Giờ ra: <span class="font-mono font-semibold text-blue-600">{{ formatTime(todayRecord.check_out) }}</span></p>
              <p v-if="todayRecord?.tong_gio">Tổng giờ: <span class="font-semibold text-purple-600">{{ Number(todayRecord.tong_gio).toFixed(2) }}h</span></p>
            </div>
          </div>

          <!-- Action buttons -->
          <div class="flex flex-col gap-3 w-full sm:w-auto">
            <button
              @click="doCheckIn"
              :disabled="!!todayRecord?.check_in || checkLoading"
              id="btn-check-in"
              class="flex items-center justify-center gap-2 px-8 py-3 rounded-xl font-semibold transition-all duration-200 w-full sm:w-48"
              :class="todayRecord?.check_in ? 'bg-gray-100 text-gray-400 cursor-not-allowed' : 'bg-green-600 text-white hover:bg-green-700 shadow-lg hover:shadow-green-500/30'"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 16l-4-4m0 0l4-4m-4 4h14m-5 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h7a3 3 0 013 3v1"/>
              </svg>
              Check-in
            </button>
            <button
              @click="doCheckOut"
              :disabled="!todayRecord?.check_in || !!todayRecord?.check_out || checkLoading"
              id="btn-check-out"
              class="flex items-center justify-center gap-2 px-8 py-3 rounded-xl font-semibold transition-all duration-200 w-full sm:w-48"
              :class="(!todayRecord?.check_in || todayRecord?.check_out) ? 'bg-gray-100 text-gray-400 cursor-not-allowed' : 'bg-blue-600 text-white hover:bg-blue-700 shadow-lg hover:shadow-blue-500/30'"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/>
              </svg>
              Check-out
            </button>
          </div>
        </div>
        <div v-if="message" :class="messageType === 'error' ? 'bg-red-50 text-red-600 border-red-100' : 'bg-green-50 text-green-700 border-green-100'"
          class="mt-4 px-4 py-3 rounded-lg text-sm border">
          {{ message }}
        </div>
      </div>

      <!-- Admin panel – check-in/out for specific employee -->
      <div v-if="userRole === 'admin'" class="card">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Chấm công cho nhân viên (Admin)</h2>
        <div class="flex gap-3 flex-wrap">
          <select v-model="selectedEmpId" class="input-field w-64">
            <option value="">Chọn nhân viên...</option>
            <option v-for="e in employees" :key="e.id" :value="e.id">{{ e.ten_nhan_vien }} ({{ e.ma_nhan_vien }})</option>
          </select>
          <button @click="adminCheckIn" :disabled="!selectedEmpId" class="btn-success flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
            Check-in
          </button>
          <button @click="adminCheckOut" :disabled="!selectedEmpId" class="btn-primary flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7"/></svg>
            Check-out
          </button>
        </div>
        <p v-if="adminMsg" class="mt-2 text-sm text-gray-600">{{ adminMsg }}</p>
      </div>

      <!-- Today overview table -->
      <div class="card p-0 overflow-hidden">
        <div class="px-6 py-4 border-b border-gray-100 flex flex-col sm:flex-row items-start sm:items-center gap-3 justify-between">
          <h2 class="font-semibold text-gray-800">Danh sách chấm công hôm nay</h2>
          <div class="flex gap-2">
            <button v-for="tab in tabs" :key="tab.key" @click="activeTab = tab.key"
              class="px-3 py-1.5 rounded-lg text-sm font-medium transition-colors"
              :class="activeTab === tab.key ? 'bg-blue-600 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'">
              {{ tab.label }}
              <span class="ml-1 text-xs opacity-75">({{ tabCount(tab.key) }})</span>
            </button>
          </div>
        </div>
        <div v-if="loadingList" class="text-center py-10 text-gray-400">Đang tải...</div>
        <table v-else class="w-full">
          <thead>
            <tr class="border-b border-gray-100">
              <th class="table-header text-left">Nhân viên</th>
              <th class="table-header text-left">Phòng ban</th>
              <th class="table-header text-center">Ca làm</th>
              <th class="table-header text-center">Giờ vào</th>
              <th class="table-header text-center">Trạng thái vào</th>
              <th class="table-header text-center">Giờ ra</th>
              <th class="table-header text-center">Trạng thái ra</th>
              <th class="table-header text-center">Tổng giờ</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="currentList.length === 0">
              <td colspan="8" class="text-center py-8 text-gray-400 text-sm">Không có dữ liệu</td>
            </tr>
            <tr v-for="r in currentList" :key="r.id || r.ma_nhan_vien" class="hover:bg-gray-50 transition-colors">
              <td class="table-cell">
                <div class="flex items-center gap-2">
                  <div class="w-7 h-7 bg-blue-100 rounded-full flex items-center justify-center text-blue-700 text-xs font-bold">
                    {{ (r.ten_nhan_vien || '?')[0].toUpperCase() }}
                  </div>
                  <div>
                    <p class="text-sm font-medium text-gray-800">{{ r.ten_nhan_vien }}</p>
                    <p class="text-xs text-gray-400 font-mono">{{ r.ma_nhan_vien }}</p>
                  </div>
                </div>
              </td>
              <td class="table-cell text-gray-500">{{ r.phong_ban || '—' }}</td>
              <td class="table-cell text-center" :class="!r.ten_ca ? 'text-gray-400 italic text-xs' : 'text-gray-700 font-medium whitespace-nowrap'">
                <div v-if="r.ten_ca">
                  {{ r.ten_ca }}
                  <span class="block text-xs text-gray-400 font-mono mt-0.5">({{ r.gio_bat_dau?.slice(0, 5) }} - {{ r.gio_ket_thuc?.slice(0, 5) }})</span>
                </div>
                <div v-else>Chưa xếp ca</div>
              </td>
              <td class="table-cell text-center font-mono text-green-600">{{ r.check_in ? formatTime(r.check_in) : '—' }}</td>
              <td class="table-cell text-center">
                <span v-if="r.check_in" :class="checkInBadge(r)" class="px-2 py-0.5 rounded-md text-xs font-semibold">
                  {{ checkInLabel(r) }}
                </span>
                <span v-else class="text-gray-300">—</span>
              </td>
              <td class="table-cell text-center font-mono text-blue-600">{{ r.check_out ? formatTime(r.check_out) : '—' }}</td>
              <td class="table-cell text-center">
                <span v-if="r.check_out" :class="checkOutBadge(r)" class="px-2 py-0.5 rounded-md text-xs font-semibold">
                  {{ checkOutLabel(r) }}
                </span>
                <span v-else class="text-gray-300">—</span>
              </td>
              <td class="table-cell text-center font-semibold text-purple-600">{{ r.tong_gio ? Number(r.tong_gio).toFixed(2) + 'h' : '—' }}</td>
            </tr>
          </tbody>
        </table>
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
  { key: 'all_ci', label: 'Đã vào' },
  { key: 'all_co', label: 'Đã ra' },
  { key: 'not_ci', label: 'Chưa vào' },
]

const currentList = computed(() => {
  if (activeTab.value === 'all_ci') return checkedInList.value
  if (activeTab.value === 'all_co') return checkedOutList.value
  return notCheckedInList.value
})

function tabCount(key) {
  if (key === 'all_ci') return checkedInList.value.length
  if (key === 'all_co') return checkedOutList.value.length
  return notCheckedInList.value.length
}

function formatTime(dt) {
  if (!dt) return '—'
  return new Date(dt).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
}

function checkInBadge(r) {
  const s = r.trang_thai
  if (['late', 'late_early'].includes(s)) return 'bg-amber-100 text-amber-700'
  return 'bg-emerald-100 text-emerald-700'
}
function checkInLabel(r) {
  const s = r.trang_thai
  if (['late', 'late_early'].includes(s)) return 'Đi muộn'
  return 'Đúng giờ'
}

function checkOutBadge(r) {
  const s = r.trang_thai
  if (['early_out', 'late_early'].includes(s)) return 'bg-orange-100 text-orange-700'
  
  if (r.gio_ket_thuc && r.check_out) {
    const co = new Date(r.check_out)
    const [h, m] = r.gio_ket_thuc.split(':').map(Number)
    const endTime = new Date(co)
    endTime.setHours(h, m, 0, 0)
    if (co > endTime && (co - endTime) / 60000 >= 30) return 'bg-purple-100 text-purple-700'
  }
  return 'bg-emerald-100 text-emerald-700'
}
function checkOutLabel(r) {
  const s = r.trang_thai
  if (['early_out', 'late_early'].includes(s)) return 'Về sớm'
  
  if (r.gio_ket_thuc && r.check_out) {
    const co = new Date(r.check_out)
    const [h, m] = r.gio_ket_thuc.split(':').map(Number)
    const endTime = new Date(co)
    endTime.setHours(h, m, 0, 0)
    if (co > endTime && (co - endTime) / 60000 >= 30) return 'Về muộn'
  }
  return 'Đúng giờ'
}

function showMsg(msg, type = 'success') {
  message.value = msg; messageType.value = type
  setTimeout(() => message.value = '', 4000)
}

async function doCheckIn() {
  checkLoading.value = true
  try {
    await attendanceAPI.checkIn(myEmployeeId.value)
    showMsg('Check-in thành công! ✅')
    await loadTodayRecord()
    await loadLists()
  } catch (e) {
    showMsg(e.response?.data?.detail || 'Lỗi check-in', 'error')
  } finally { checkLoading.value = false }
}

async function doCheckOut() {
  checkLoading.value = true
  try {
    await attendanceAPI.checkOut(myEmployeeId.value)
    showMsg('Check-out thành công! 👋')
    await loadTodayRecord()
    await loadLists()
  } catch (e) {
    showMsg(e.response?.data?.detail || 'Lỗi check-out', 'error')
  } finally { checkLoading.value = false }
}

async function adminCheckIn() {
  try {
    await attendanceAPI.checkIn(Number(selectedEmpId.value))
    adminMsg.value = 'Check-in thành công!'
    await loadLists()
  } catch (e) { adminMsg.value = e.response?.data?.detail || 'Lỗi' }
}
async function adminCheckOut() {
  try {
    await attendanceAPI.checkOut(Number(selectedEmpId.value))
    adminMsg.value = 'Check-out thành công!'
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
    checkedInList.value = ci.data
    checkedOutList.value = co.data
    notCheckedInList.value = nci.data
  } catch (e) { console.error(e) }
  finally { loadingList.value = false }
}

onMounted(async () => {
  await loadTodayRecord()
  await loadLists()
  if (userRole.value === 'admin') {
    const res = await employeeAPI.list({ trang_thai: 'active' })
    employees.value = res.data
  }
})
</script>
