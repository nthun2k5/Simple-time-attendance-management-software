<template>
  <div class="flex h-screen bg-gray-50">
    <!-- Sidebar -->
    <aside class="w-64 bg-white text-gray-700 flex flex-col shadow-lg border-r border-gray-100">
      <!-- Logo -->
      <div class="p-5 border-b border-gray-100">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 bg-white rounded-xl flex items-center justify-center shadow-md shadow-gray-100 overflow-hidden border border-gray-100">
            <img src="/logo.png" alt="Logo" class="w-full h-full object-cover" />
          </div>
          <div>
            <div class="font-bold text-gray-800 text-sm leading-tight">Antigravity HRMS</div>
            <div class="text-gray-400 text-[10px] uppercase tracking-wider font-semibold mt-0.5">Human Resources</div>
          </div>
        </div>
      </div>

      <!-- Nav links -->
      <nav class="flex-1 p-3 space-y-1">
        <router-link
          v-for="item in navItems"
          :key="item.to"
          :to="item.to"
          class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-gray-500 hover:bg-blue-50 hover:text-blue-700 transition-all duration-150 group font-medium text-sm"
          active-class="bg-blue-50 text-blue-700 shadow-sm"
        >
          <span class="w-5 h-5 flex-shrink-0 group-[.router-link-active]:text-blue-600" v-html="item.icon"></span>
          <span>{{ item.label }}</span>
        </router-link>
      </nav>

      <!-- User info -->
      <div class="p-3 border-t border-gray-100">
        <div class="flex items-center gap-3 px-3 py-2.5 rounded-xl bg-gray-50 border border-gray-100">
          <div class="w-8 h-8 bg-gradient-to-br from-blue-400 to-indigo-500 rounded-full flex items-center justify-center text-white text-sm font-bold flex-shrink-0">
            {{ userInitial }}
          </div>
          <div class="flex-1 min-w-0">
            <div class="text-sm font-semibold text-gray-700 truncate">{{ userName }}</div>
            <div class="text-xs text-gray-400 truncate">{{ userRole }}</div>
          </div>
          <button @click="logout" class="text-gray-400 hover:text-red-500 transition-colors p-1 rounded-lg hover:bg-red-50" title="Đăng xuất">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
            </svg>
          </button>
        </div>
      </div>
    </aside>

    <!-- Main content -->
    <div class="flex-1 flex flex-col overflow-hidden">
      <!-- Top bar -->
      <header class="bg-white border-b border-gray-100 px-6 py-3.5 flex items-center justify-between shadow-sm">
        <div>
          <h1 class="text-lg font-bold text-gray-800">{{ currentPageTitle }}</h1>
          <p class="text-xs text-gray-400 mt-0.5">{{ currentDate }}</p>
        </div>
        <div class="flex items-center gap-2 px-3 py-1.5 bg-green-50 rounded-full border border-green-100">
          <div class="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
          <span class="text-xs text-green-600 font-medium">Hệ thống hoạt động</span>
        </div>
      </header>

      <!-- Page content -->
      <main class="flex-1 overflow-y-auto p-6 bg-gray-50">
        <slot />
      </main>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const user = computed(() => {
  try { return JSON.parse(localStorage.getItem('user') || '{}') }
  catch { return {} }
})
const userName = computed(() => user.value.ten_nhan_vien || 'Người dùng')
const userInitial = computed(() => (userName.value[0] || 'U').toUpperCase())
const userRole = computed(() => user.value.role === 'admin' ? 'Quản trị viên' : 'Nhân viên')

const allNavItems = [
  {
    to: '/dashboard', label: 'Dashboard',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/></svg>`,
    roles: ['admin', 'user']
  },
  {
    to: '/phong-ban', label: 'Phòng ban',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>`,
    roles: ['admin']
  },
  {
    to: '/nhan-vien', label: 'Nhân viên',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z"/></svg>`,
    roles: ['admin']
  },
  {
    to: '/cham-cong', label: 'Chấm công',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>`,
    roles: ['user']
  },
  {
    to: '/bao-cao', label: 'Báo cáo',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 17v-2m3 2v-4m3 4v-6m2 10H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>`,
    roles: ['admin', 'user']
  },
  {
    to: '/tai-khoan', label: 'Tài khoản',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>`,
    roles: ['admin', 'user']
  },
  {
    to: '/nghi-phep', label: 'Nghỉ phép',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>`,
    roles: ['admin', 'user']
  },
]

const userRoleCode = computed(() => user.value.role === 'admin' ? 'admin' : 'user')
const navItems = computed(() => allNavItems.filter(item => item.roles.includes(userRoleCode.value)))

const pageMap = {
  '/dashboard': 'Dashboard',
  '/phong-ban': 'Danh mục Phòng ban',
  '/nhan-vien': 'Quản lý Nhân viên',
  '/cham-cong': 'Chấm công',
  '/bao-cao': 'Báo cáo',
  '/tai-khoan': 'Tài khoản của tôi',
  '/nghi-phep': 'Quản lý Nghỉ phép',
}
const currentPageTitle = computed(() => pageMap[route.path] || 'PMQL Nhân Sự')

const currentDate = computed(() => {
  return new Date().toLocaleDateString('vi-VN', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })
})

function logout() {
  localStorage.removeItem('user')
  router.push('/login')
}
</script>
