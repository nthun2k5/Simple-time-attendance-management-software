<template>
  <div class="min-h-screen bg-[#F8FAFC] flex items-center justify-center font-sans">
    <!-- Main Container -->
    <div class="w-full h-screen lg:flex overflow-hidden relative">
      
      <!-- Left Side: Image & Branding (Visible on Desktop) -->
      <div class="hidden lg:flex lg:w-3/5 xl:w-2/3 relative overflow-hidden bg-indigo-900">
        <img 
          src="/login_bg_office.png" 
          alt="Office Background" 
          class="absolute inset-0 w-full h-full object-cover opacity-60 mix-blend-overlay scale-110 hover:scale-100 transition-transform duration-[10s] ease-linear"
        />
        <div class="absolute inset-0 bg-gradient-to-tr from-indigo-950/80 via-transparent to-blue-900/40"></div>
        
        <!-- Content Overlay -->
        <div class="relative z-10 flex flex-col justify-between h-full p-16 text-white">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 bg-white/20 backdrop-blur-md rounded-lg flex items-center justify-center border border-white/30 overflow-hidden">
              <img src="/logo.png" alt="Logo" class="w-full h-full object-cover" />
            </div>
            <span class="text-xl font-bold tracking-tight uppercase">Antigravity HRMS</span>
          </div>
          
          <div class="max-w-xl">
            <h2 class="text-5xl font-extrabold leading-tight mb-6">
              Giải pháp quản lý nhân sự <br/>
              <span class="text-blue-400">thế hệ mới.</span>
            </h2>
            <p class="text-lg text-indigo-100/80 leading-relaxed mb-8">
              Tối ưu hóa quy trình chấm công, quản lý nghỉ phép và theo dõi hiệu suất làm việc của nhân viên một cách thông minh, chính xác và minh bạch.
            </p>
            <div class="flex gap-4">
              <div class="flex -space-x-3">
                <div v-for="i in 4" :key="i" class="w-10 h-10 rounded-full border-2 border-indigo-900 bg-indigo-200 flex items-center justify-center text-xs font-bold text-indigo-900">
                  {{ ['A', 'B', 'C', 'D'][i-1] }}
                </div>
              </div>
              <p class="text-sm self-center text-indigo-200">+1,200 nhân viên đang sử dụng</p>
            </div>
          </div>
          
          <div class="text-sm text-indigo-300">
            &copy; 2026 Antigravity Team. All rights reserved.
          </div>
        </div>
      </div>

      <!-- Right Side: Login Form -->
      <div class="w-full lg:w-2/5 xl:w-1/3 flex flex-col justify-center items-center p-8 sm:p-12 bg-white relative z-20 shadow-[-20px_0_50px_rgba(0,0,0,0.05)]">
        
        <div class="w-full max-w-sm">
          <!-- Mobile Branding -->
          <div class="lg:hidden flex flex-col items-center mb-10">
            <div class="w-16 h-16 bg-white rounded-2xl flex items-center justify-center mb-4 shadow-xl shadow-indigo-100 overflow-hidden border border-gray-100">
              <img src="/logo.png" alt="Logo" class="w-full h-full object-cover" />
            </div>
            <h1 class="text-2xl font-bold text-gray-900 uppercase tracking-wider">Antigravity HRMS</h1>
          </div>

          <div class="mb-10">
            <h3 class="text-3xl font-bold text-gray-900 mb-2">Đăng nhập</h3>
            <p class="text-gray-500">Chào mừng bạn quay trở lại! Vui lòng nhập thông tin tài khoản.</p>
          </div>

          <!-- Error Alert -->
          <div v-if="error" class="mb-6 p-4 rounded-xl bg-red-50 border border-red-100 flex items-start gap-3 text-red-600 animate-shake">
            <svg class="w-5 h-5 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            <p class="text-sm font-medium">{{ error }}</p>
          </div>

          <!-- Form -->
          <form @submit.prevent="handleLogin" class="space-y-6">
            <div class="space-y-1.5">
              <label class="text-sm font-semibold text-gray-700">Tên đăng nhập</label>
              <div class="relative group">
                <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                </div>
                <input
                  v-model="form.username"
                  type="text"
                  placeholder="admin / 12345678"
                  required
                  class="w-full bg-gray-50/50 border border-gray-200 text-gray-900 text-sm rounded-xl block pl-11 p-3.5 outline-none focus:ring-4 focus:ring-indigo-50 focus:border-indigo-500 transition-all"
                />
              </div>
            </div>

            <div class="space-y-1.5">
              <div class="flex justify-between items-center">
                <label class="text-sm font-semibold text-gray-700">Mật khẩu</label>
                <a href="#" class="text-xs font-semibold text-indigo-600 hover:text-indigo-500">Quên mật khẩu?</a>
              </div>
              <div class="relative group">
                <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/></svg>
                </div>
                <input
                  v-model="form.password"
                  :type="showPwd ? 'text' : 'password'"
                  placeholder="••••••••"
                  required
                  class="w-full bg-gray-50/50 border border-gray-200 text-gray-900 text-sm rounded-xl block pl-11 pr-12 p-3.5 outline-none focus:ring-4 focus:ring-indigo-50 focus:border-indigo-500 transition-all"
                />
                <button type="button" @click="showPwd = !showPwd" class="absolute inset-y-0 right-0 pr-4 flex items-center text-gray-400 hover:text-gray-600 transition-colors">
                  <svg v-if="!showPwd" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
                  <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.875 18.825A10.05 10.05 0 0112 19c-4.478 0-8.268-2.943-9.543-7a9.97 9.97 0 011.563-3.029m5.858.908a3 3 0 114.243 4.243M9.878 9.878l4.242 4.242M9.88 9.88l-3.29-3.29m7.532 7.532l3.29 3.29M3 3l3.59 3.59m0 0A9.953 9.953 0 0112 5c4.478 0 8.268 2.943 9.543 7a10.025 10.025 0 01-4.132 5.411m0 0L21 21"/></svg>
                </button>
              </div>
            </div>

            <div class="flex items-center">
              <input id="remember" type="checkbox" class="w-4 h-4 text-indigo-600 bg-gray-100 border-gray-300 rounded focus:ring-indigo-500 focus:ring-2">
              <label for="remember" class="ml-2 text-sm font-medium text-gray-500">Ghi nhớ đăng nhập</label>
            </div>

            <button
              type="submit"
              :disabled="loading"
              class="w-full text-white bg-indigo-600 hover:bg-indigo-700 focus:ring-4 focus:outline-none focus:ring-indigo-300 font-bold rounded-xl text-md px-5 py-4 text-center transition-all shadow-lg shadow-indigo-100 hover:shadow-indigo-200 active:scale-95 disabled:opacity-70"
            >
              <span v-if="loading" class="flex items-center justify-center gap-2">
                <svg class="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
                </svg>
                Đang kiểm tra...
              </span>
              <span v-else>Đăng nhập ngay</span>
            </button>
          </form>

        </div>
        
        <!-- Decorative blob -->
        <div class="absolute -bottom-24 -right-24 w-64 h-64 bg-indigo-50 rounded-full blur-3xl opacity-50 pointer-events-none"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { authAPI } from '../services/api'

const router = useRouter()
const form = ref({ username: '', password: '' })
const loading = ref(false)
const error = ref('')
const showPwd = ref(false)

async function handleLogin() {
  loading.value = true
  error.value = ''
  try {
    const res = await authAPI.login(form.value)
    localStorage.setItem('user', JSON.stringify(res.data))
    router.push('/dashboard')
  } catch (e) {
    error.value = e.response?.data?.detail || 'Đăng nhập thất bại. Vui lòng kiểm tra lại tài khoản hoặc mật khẩu.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
@keyframes shake {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(-5px); }
  75% { transform: translateX(5px); }
}
.animate-shake {
  animation: shake 0.3s ease-in-out;
}
</style>
