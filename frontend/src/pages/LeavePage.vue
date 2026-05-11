<template>
  <AppLayout>
    <div class="space-y-6">
      <!-- Employee Section: Submit Request -->
      <div v-if="userRole !== 'admin'" class="card">
        <h2 class="text-lg font-semibold text-gray-800 mb-4">Xin nghỉ phép</h2>
        <form @submit.prevent="submitRequest" class="space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Từ ngày</label>
              <input v-model="form.start_date" type="date" class="input-field" required />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Đến ngày</label>
              <input v-model="form.end_date" type="date" class="input-field" required />
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Lý do nghỉ</label>
            <textarea v-model="form.reason" class="input-field min-h-[100px]" placeholder="Nhập lý do nghỉ phép..." required></textarea>
          </div>
          <div class="flex justify-end">
            <button type="submit" :disabled="submitting" class="btn-primary flex items-center gap-2">
              <svg v-if="submitting" class="animate-spin h-4 w-4" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
              Gửi yêu cầu
            </button>
          </div>
        </form>
        <p v-if="msg" :class="msgType === 'error' ? 'text-red-500' : 'text-green-500'" class="mt-2 text-sm">{{ msg }}</p>
      </div>

      <!-- Employee Section: My Requests -->
      <div v-if="userRole !== 'admin'" class="card p-0 overflow-hidden">
        <div class="px-6 py-4 border-b border-gray-100">
          <h2 class="font-semibold text-gray-800">Lịch sử xin nghỉ của tôi</h2>
        </div>
        <table class="w-full">
          <thead>
            <tr class="border-b border-gray-100">
              <th class="table-header text-left">Ngày nghỉ</th>
              <th class="table-header text-left">Lý do</th>
              <th class="table-header text-center">Trạng thái</th>
              <th class="table-header text-left">Ghi chú Admin</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="myRequests.length === 0">
              <td colspan="4" class="text-center py-8 text-gray-400 text-sm">Chưa có yêu cầu nào</td>
            </tr>
            <tr v-for="r in myRequests" :key="r.id" class="hover:bg-gray-50 transition-colors">
              <td class="table-cell">
                <p class="text-sm font-medium text-gray-800">
                  {{ formatDate(r.start_date) }} <span class="text-gray-400">→</span> {{ formatDate(r.end_date) }}
                </p>
              </td>
              <td class="table-cell text-sm text-gray-600 max-w-xs truncate">{{ r.reason }}</td>
              <td class="table-cell text-center">
                <span :class="statusBadge(r.status)" class="badge">{{ statusLabel(r.status) }}</span>
              </td>
              <td class="table-cell text-xs text-gray-500">{{ r.comment || '—' }}</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Admin Section: Approve Requests -->
      <div v-if="userRole === 'admin'" class="card p-0 overflow-hidden">
        <div class="px-6 py-4 border-b border-gray-100 flex justify-between items-center">
          <h2 class="font-semibold text-gray-800">Duyệt nghỉ phép (Admin)</h2>
          <div class="flex gap-2">
             <button @click="activeStatus = ''" :class="activeStatus === '' ? 'bg-blue-600 text-white' : 'bg-gray-100'" class="px-3 py-1 rounded-lg text-xs font-medium">Tất cả</button>
             <button @click="activeStatus = 'pending'" :class="activeStatus === 'pending' ? 'bg-amber-600 text-white' : 'bg-gray-100'" class="px-3 py-1 rounded-lg text-xs font-medium">Chờ duyệt</button>
          </div>
        </div>
        <table class="w-full">
          <thead>
            <tr class="border-b border-gray-100">
              <th class="table-header text-left">Nhân viên</th>
              <th class="table-header text-left">Ngày nghỉ</th>
              <th class="table-header text-left">Lý do</th>
              <th class="table-header text-center">Trạng thái</th>
              <th class="table-header text-center">Thao tác</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="allRequests.length === 0">
              <td colspan="5" class="text-center py-8 text-gray-400 text-sm">Không có yêu cầu nào</td>
            </tr>
            <tr v-for="r in allRequests" :key="r.id" class="hover:bg-gray-50 transition-colors">
              <td class="table-cell">
                <p class="text-sm font-medium text-gray-800">{{ r.ten_nhan_vien }}</p>
                <p class="text-xs text-gray-400 font-mono">{{ r.ma_nhan_vien }}</p>
              </td>
              <td class="table-cell">
                <p class="text-sm font-medium">
                  {{ formatDate(r.start_date) }} <span class="text-gray-400">→</span> {{ formatDate(r.end_date) }}
                </p>
              </td>
              <td class="table-cell text-sm text-gray-600 max-w-xs">{{ r.reason }}</td>
              <td class="table-cell text-center">
                <span :class="statusBadge(r.status)" class="badge">{{ statusLabel(r.status) }}</span>
              </td>
              <td class="table-cell">
                <div v-if="r.status === 'pending'" class="flex justify-center gap-2">
                  <button @click="openActionModal(r, 'approve')" class="p-1.5 text-emerald-600 hover:bg-emerald-50 rounded-lg title='Duyệt'">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                  </button>
                  <button @click="openActionModal(r, 'reject')" class="p-1.5 text-red-600 hover:bg-red-50 rounded-lg title='Từ chối'">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
                  </button>
                </div>
                <div v-else class="text-center text-xs text-gray-400 italic">Đã xử lý</div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Modal for admin comment -->
    <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm">
      <div class="bg-white rounded-2xl shadow-2xl w-full max-w-md p-6 animate-in fade-in zoom-in duration-200">
        <h3 class="text-xl font-bold text-gray-800 mb-4">{{ modalType === 'approve' ? 'Duyệt nghỉ phép' : 'Từ chối nghỉ phép' }}</h3>
        <p class="text-sm text-gray-600 mb-4">Nhân viên: <span class="font-bold">{{ selectedRequest.ten_nhan_vien }}</span></p>
        <textarea v-model="adminComment" class="input-field min-h-[100px]" placeholder="Nhập ghi chú (không bắt buộc)..."></textarea>
        <div class="flex justify-end gap-3 mt-6">
          <button @click="showModal = false" class="px-4 py-2 text-gray-500 hover:text-gray-700 font-medium">Hủy</button>
          <button @click="confirmAction" 
            :class="modalType === 'approve' ? 'bg-emerald-600 hover:bg-emerald-700' : 'bg-red-600 hover:bg-red-700'"
            class="px-6 py-2 text-white rounded-xl font-bold shadow-lg transition-all">
            {{ modalType === 'approve' ? 'Xác nhận Duyệt' : 'Xác nhận Từ chối' }}
          </button>
        </div>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { leaveAPI } from '../services/api'

const user = computed(() => JSON.parse(localStorage.getItem('user') || '{}'))
const userRole = computed(() => user.value.role)

const form = ref({
  start_date: '',
  end_date: '',
  reason: ''
})
const submitting = ref(false)
const msg = ref('')
const msgType = ref('success')

const myRequests = ref([])
const allRequests = ref([])
const activeStatus = ref('pending')

const showModal = ref(false)
const modalType = ref('approve')
const selectedRequest = ref(null)
const adminComment = ref('')

async function submitRequest() {
  submitting.value = true
  try {
    await leaveAPI.create({ ...form.value, employee_id: user.value.employee_id })
    msg.value = 'Đã gửi yêu cầu nghỉ phép thành công!'
    msgType.value = 'success'
    form.value = { start_date: '', end_date: '', reason: '' }
    loadMyRequests()
  } catch (e) {
    msg.value = e.response?.data?.detail || 'Lỗi gửi yêu cầu'
    msgType.value = 'error'
  } finally { submitting.value = false }
}

async function loadMyRequests() {
  const res = await leaveAPI.myRequests(user.value.employee_id)
  myRequests.value = res.data
}

async function loadAllRequests() {
  const res = await leaveAPI.allRequests({ status: activeStatus.value || undefined })
  allRequests.value = res.data
}

function openActionModal(request, type) {
  selectedRequest.value = request
  modalType.value = type
  adminComment.value = ''
  showModal.value = true
}

async function confirmAction() {
  try {
    const approver_id = user.value.employee_id
    if (modalType.value === 'approve') {
      await leaveAPI.approve(selectedRequest.value.id, approver_id, adminComment.value)
    } else {
      await leaveAPI.reject(selectedRequest.value.id, approver_id, adminComment.value)
    }
    showModal.value = false
    loadAllRequests()
  } catch (e) {
    alert(e.response?.data?.detail || 'Lỗi xử lý')
  }
}

function formatDate(d) {
  if (!d) return '—'
  return new Date(d).toLocaleDateString('vi-VN')
}

function statusBadge(s) {
  if (s === 'pending') return 'bg-amber-100 text-amber-700'
  if (s === 'approved') return 'bg-emerald-100 text-emerald-700'
  return 'bg-red-100 text-red-700'
}

function statusLabel(s) {
  if (s === 'pending') return 'Chờ duyệt'
  if (s === 'approved') return 'Đã duyệt'
  return 'Từ chối'
}

watch(activeStatus, () => {
  loadAllRequests()
})

onMounted(() => {
  if (userRole.value === 'admin') {
    loadAllRequests()
  } else {
    loadMyRequests()
  }
})
</script>
