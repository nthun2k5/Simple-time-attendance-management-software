<template>
  <AppLayout>
    <div class="space-y-6">
      <!-- Profile Info Card -->
      <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
        <h2 class="text-lg font-bold text-gray-800 mb-4 flex items-center gap-2">
          <svg class="w-5 h-5 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
          </svg>
          Thông tin cá nhân
        </h2>
        
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium text-gray-500 mb-1">Mã nhân viên</label>
            <div class="p-2.5 bg-gray-50 rounded-xl border border-gray-100 text-gray-700 font-medium">
              {{ user.ma_nhan_vien || 'Không có' }}
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-500 mb-1">Họ và tên</label>
            <div class="p-2.5 bg-gray-50 rounded-xl border border-gray-100 text-gray-700 font-medium">
              {{ user.ten_nhan_vien || 'Không có' }}
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-500 mb-1">Tài khoản (Username)</label>
            <div class="p-2.5 bg-gray-50 rounded-xl border border-gray-100 text-gray-700 font-medium">
              {{ user.username || 'Không có' }}
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-500 mb-1">Phòng ban</label>
            <div class="p-2.5 bg-gray-50 rounded-xl border border-gray-100 text-gray-700 font-medium">
              {{ user.phong_ban || 'Không có' }}
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-500 mb-1">Vai trò</label>
            <div class="p-2.5 bg-gray-50 rounded-xl border border-gray-100 text-gray-700 font-medium">
              {{ user.role === 'admin' ? 'Quản trị viên' : 'Nhân viên' }}
            </div>
          </div>
        </div>
      </div>

      <!-- Change Password Card -->
      <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">
        <h2 class="text-lg font-bold text-gray-800 mb-4 flex items-center gap-2">
          <svg class="w-5 h-5 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
          </svg>
          Đổi mật khẩu
        </h2>
        
        <form @submit.prevent="handleChangePassword" class="max-w-md space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Mật khẩu hiện tại</label>
            <input 
              v-model="form.oldPassword" 
              type="password" 
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
              placeholder="Nhập mật khẩu hiện tại"
            >
          </div>
          
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Mật khẩu mới</label>
            <input 
              v-model="form.newPassword" 
              type="password" 
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
              placeholder="Nhập mật khẩu mới"
            >
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Xác nhận mật khẩu mới</label>
            <input 
              v-model="form.confirmPassword" 
              type="password" 
              required
              class="w-full px-3 py-2 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
              placeholder="Nhập lại mật khẩu mới"
            >
          </div>

          <div v-if="errorMsg" class="p-3 bg-red-50 text-red-600 text-sm rounded-xl border border-red-100 flex items-start gap-2">
            <svg class="w-5 h-5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            {{ errorMsg }}
          </div>

          <div v-if="successMsg" class="p-3 bg-green-50 text-green-600 text-sm rounded-xl border border-green-100 flex items-start gap-2">
            <svg class="w-5 h-5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            {{ successMsg }}
          </div>

          <button 
            type="submit" 
            :disabled="isSubmitting"
            class="bg-blue-600 text-white px-4 py-2 rounded-xl hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed font-medium w-full sm:w-auto mt-2"
          >
            {{ isSubmitting ? 'Đang lưu...' : 'Lưu mật khẩu mới' }}
          </button>
        </form>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, computed } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { authAPI } from '../services/api'

const user = computed(() => {
  try {
    return JSON.parse(localStorage.getItem('user') || '{}')
  } catch {
    return {}
  }
})

const form = ref({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const errorMsg = ref('')
const successMsg = ref('')
const isSubmitting = ref(false)

async function handleChangePassword() {
  errorMsg.value = ''
  successMsg.value = ''
  
  if (form.value.newPassword !== form.value.confirmPassword) {
    errorMsg.value = 'Mật khẩu xác nhận không khớp'
    return
  }

  if (form.value.newPassword.length < 6) {
    errorMsg.value = 'Mật khẩu mới phải có ít nhất 6 ký tự'
    return
  }

  isSubmitting.value = true
  try {
    await authAPI.changePassword({
      employee_id: user.value.employee_id,
      old_password: form.value.oldPassword,
      new_password: form.value.newPassword
    })
    
    successMsg.value = 'Đổi mật khẩu thành công'
    form.value = {
      oldPassword: '',
      newPassword: '',
      confirmPassword: ''
    }
  } catch (err) {
    errorMsg.value = err.response?.data?.detail || 'Có lỗi xảy ra khi đổi mật khẩu'
  } finally {
    isSubmitting.value = false
  }
}
</script>
