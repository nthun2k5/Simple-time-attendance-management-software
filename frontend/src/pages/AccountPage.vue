<template>
  <AppLayout>
    <div class="max-w-5xl mx-auto space-y-8 animate-fade-in">
      
      <!-- Profile Header Hero -->
      <div class="relative overflow-hidden bg-white rounded-3xl shadow-xl shadow-gray-100 border border-gray-100">
        <!-- Cover Background Gradient -->
        <div class="h-32 bg-gradient-to-r from-indigo-600 via-blue-600 to-indigo-700"></div>
        
        <div class="px-8 pb-8 -mt-12 flex flex-col md:flex-row items-end gap-6 relative z-10">
          <!-- Avatar -->
          <div class="w-32 h-32 rounded-3xl bg-white p-1.5 shadow-2xl shadow-indigo-100">
            <div class="w-full h-full rounded-2xl bg-gradient-to-br from-indigo-500 to-blue-600 flex items-center justify-center text-4xl font-black text-white uppercase tracking-tighter">
              {{ (user.ten_nhan_vien || '?')[0] }}
            </div>
          </div>
          
          <!-- Name and Basic Info -->
          <div class="flex-1 pb-2">
            <h1 class="text-3xl font-black text-gray-900 tracking-tight">{{ user.ten_nhan_vien }}</h1>
            <div class="flex flex-wrap gap-3 mt-2">
              <span class="px-3 py-1 bg-indigo-50 text-indigo-700 rounded-full text-xs font-bold uppercase tracking-wider border border-indigo-100">
                {{ user.role === 'admin' ? 'Quản trị viên' : 'Nhân viên' }}
              </span>
              <span class="px-3 py-1 bg-gray-50 text-gray-500 rounded-full text-xs font-bold uppercase tracking-wider border border-gray-100 flex items-center gap-1.5">
                <div class="w-1.5 h-1.5 bg-emerald-500 rounded-full animate-pulse"></div>
                Đang hoạt động
              </span>
            </div>
          </div>
          
          <!-- Quick Action -->
          <div class="pb-2">
            <div class="text-right text-xs text-gray-400 font-medium">Tham gia từ</div>
            <div class="text-sm font-bold text-gray-700">{{ user.ngay_tao ? new Date(user.ngay_tao).toLocaleDateString('vi-VN') : '11/05/2026' }}</div>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Left: Information Sections -->
        <div class="lg:col-span-2 space-y-8">
          <!-- Personal Info -->
          <div class="bg-white rounded-3xl shadow-xl shadow-gray-100 border border-gray-100 p-8">
            <h2 class="text-xl font-bold text-gray-900 mb-8 flex items-center gap-3">
              <div class="w-10 h-10 bg-indigo-50 text-indigo-600 rounded-xl flex items-center justify-center">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" /></svg>
              </div>
              Thông tin chi tiết
            </h2>
            
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-y-8 gap-x-12">
              <div class="space-y-1.5">
                <label class="text-xs font-bold text-gray-400 uppercase tracking-widest">Mã nhân viên</label>
                <p class="text-lg font-bold text-gray-800 font-mono">{{ user.ma_nhan_vien || '—' }}</p>
              </div>
              
              <div class="space-y-1.5">
                <label class="text-xs font-bold text-gray-400 uppercase tracking-widest">Tài khoản</label>
                <p class="text-lg font-bold text-gray-800">{{ user.username || '—' }}</p>
              </div>
              
              <div class="space-y-1.5 border-t border-gray-50 pt-4">
                <label class="text-xs font-bold text-gray-400 uppercase tracking-widest">Phòng ban</label>
                <div class="flex items-center gap-2.5 mt-1">
                  <div class="w-8 h-8 bg-blue-50 text-blue-600 rounded-lg flex items-center justify-center">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" /></svg>
                  </div>
                  <p class="text-lg font-bold text-gray-800">{{ user.phong_ban || 'Văn phòng' }}</p>
                </div>
              </div>
              
              <div class="space-y-1.5 border-t border-gray-50 pt-4">
                <label class="text-xs font-bold text-gray-400 uppercase tracking-widest">Email doanh nghiệp</label>
                <p class="text-lg font-bold text-indigo-600 truncate">{{ user.username }}@antigravity.vn</p>
              </div>
            </div>
          </div>
          
          <!-- Account Summary -->
          <div class="bg-gradient-to-br from-indigo-900 to-blue-900 rounded-3xl p-8 text-white">
            <h3 class="text-lg font-bold mb-4">Hoạt động tài khoản</h3>
            <div class="grid grid-cols-2 gap-4">
              <div class="bg-white/10 backdrop-blur-md rounded-2xl p-4 border border-white/10">
                <div class="text-xs text-indigo-200 uppercase font-bold tracking-wider mb-1">Trạng thái</div>
                <div class="text-xl font-black">Chính thức</div>
              </div>
              <div class="bg-white/10 backdrop-blur-md rounded-2xl p-4 border border-white/10">
                <div class="text-xs text-indigo-200 uppercase font-bold tracking-wider mb-1">Bảo mật</div>
                <div class="text-xl font-black">Cấp độ 2</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Right: Change Password -->
        <div class="space-y-8">
          <div class="bg-white rounded-3xl shadow-xl shadow-gray-100 border border-gray-100 p-8 h-full">
            <h2 class="text-xl font-bold text-gray-900 mb-8 flex items-center gap-3">
              <div class="w-10 h-10 bg-rose-50 text-rose-600 rounded-xl flex items-center justify-center">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" /></svg>
              </div>
              Bảo mật
            </h2>
            
            <form @submit.prevent="handleChangePassword" class="space-y-6">
              <div class="space-y-2">
                <label class="text-sm font-bold text-gray-700">Mật khẩu cũ</label>
                <input 
                  v-model="form.oldPassword" 
                  type="password" 
                  required
                  class="w-full px-4 py-3 bg-gray-50 border border-gray-100 rounded-2xl focus:ring-4 focus:ring-indigo-50 focus:border-indigo-500 focus:bg-white outline-none transition-all text-sm"
                  placeholder="••••••••"
                >
              </div>
              
              <div class="space-y-2">
                <label class="text-sm font-bold text-gray-700">Mật khẩu mới</label>
                <input 
                  v-model="form.newPassword" 
                  type="password" 
                  required
                  class="w-full px-4 py-3 bg-gray-50 border border-gray-100 rounded-2xl focus:ring-4 focus:ring-indigo-50 focus:border-indigo-500 focus:bg-white outline-none transition-all text-sm"
                  placeholder="Tối thiểu 6 ký tự"
                >
              </div>

              <div class="space-y-2">
                <label class="text-sm font-bold text-gray-700">Xác nhận lại</label>
                <input 
                  v-model="form.confirmPassword" 
                  type="password" 
                  required
                  class="w-full px-4 py-3 bg-gray-50 border border-gray-100 rounded-2xl focus:ring-4 focus:ring-indigo-50 focus:border-indigo-500 focus:bg-white outline-none transition-all text-sm"
                  placeholder="••••••••"
                >
              </div>

              <!-- Alerts -->
              <div v-if="errorMsg" class="p-4 bg-red-50 text-red-600 text-xs font-bold rounded-2xl border border-red-100 flex items-start gap-2 animate-shake">
                <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
                {{ errorMsg }}
              </div>

              <div v-if="successMsg" class="p-4 bg-emerald-50 text-emerald-600 text-xs font-bold rounded-2xl border border-emerald-100 flex items-start gap-2">
                <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
                {{ successMsg }}
              </div>

              <button 
                type="submit" 
                :disabled="isSubmitting"
                class="w-full bg-indigo-600 text-white py-4 rounded-2xl font-black text-sm uppercase tracking-widest hover:bg-indigo-700 shadow-lg shadow-indigo-100 transition-all active:scale-95 disabled:opacity-50"
              >
                {{ isSubmitting ? 'Đang cập nhật...' : 'Cập nhật mật khẩu' }}
              </button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, computed } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { authAPI } from '../services/api'

const user = computed(() => {
  try { return JSON.parse(localStorage.getItem('user') || '{}') }
  catch { return {} }
})

const form = ref({ oldPassword: '', newPassword: '', confirmPassword: '' })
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
    
    successMsg.value = 'Cập nhật mật khẩu thành công!'
    form.value = { oldPassword: '', newPassword: '', confirmPassword: '' }
  } catch (err) {
    errorMsg.value = err.response?.data?.detail || 'Lỗi: Mật khẩu cũ không chính xác'
  } finally {
    isSubmitting.value = false
  }
}
</script>

<style scoped>
.animate-fade-in { animation: fadeIn 0.6s ease-out; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
@keyframes shake { 0%, 100% { transform: translateX(0); } 25% { transform: translateX(-4px); } 75% { transform: translateX(4px); } }
.animate-shake { animation: shake 0.3s ease-in-out; }
</style>
