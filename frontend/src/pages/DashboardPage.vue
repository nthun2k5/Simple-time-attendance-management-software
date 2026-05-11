<template>
  <AppLayout>
    <!-- Giao diện Admin -->
    <div v-if="isAdmin" class="space-y-6">
      <!-- Stats cards -->
      <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-5">
        <div
          v-for="stat in stats" :key="stat.label"
          class="bg-white rounded-2xl shadow-sm border border-gray-100 p-5 flex items-center gap-4 hover:shadow-md hover:-translate-y-0.5 transition-all duration-200 cursor-default"
        >
          <div :class="`w-14 h-14 ${stat.bg} rounded-2xl flex items-center justify-center flex-shrink-0 shadow-sm`">
            <span v-html="stat.icon" :class="`w-7 h-7 ${stat.iconColor}`"></span>
          </div>
          <div>
            <p class="text-xs text-gray-500 font-medium uppercase tracking-wide">{{ stat.label }}</p>
            <p class="text-3xl font-bold text-gray-800 mt-0.5">
              <span v-if="loading" class="text-2xl text-gray-300 animate-pulse">···</span>
              <span v-else>{{ stat.value }}</span>
            </p>
          </div>
        </div>
      </div>

      <!-- Charts and New Employees -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <div class="card lg:col-span-2">
          <h2 class="font-semibold text-gray-800 mb-4 flex items-center gap-2">
            <span class="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center text-blue-600">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
            </span>
            Lượt chấm công 7 ngày qua
          </h2>
          <div class="h-72 w-full relative">
            <Line v-if="chartData" :data="chartData" :options="chartOptions" />
            <div v-else class="absolute inset-0 flex items-center justify-center text-gray-300">Đang tải...</div>
          </div>
        </div>

        <div class="card">
          <h2 class="font-semibold text-gray-800 mb-4 flex items-center gap-2">
            <span class="w-8 h-8 bg-purple-100 rounded-lg flex items-center justify-center text-purple-600">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/></svg>
            </span>
            Nhân sự tham gia gần đây
          </h2>
          <div class="space-y-3">
            <div v-for="emp in newEmps" :key="emp.id" class="flex items-center gap-3 p-2 rounded-lg hover:bg-gray-50 border border-transparent transition-colors">
              <div class="w-8 h-8 bg-purple-50 text-purple-600 rounded-full flex items-center justify-center font-bold text-sm">
                {{ emp.ten_nhan_vien[0] }}
              </div>
              <div class="flex-1 min-w-0">
                <p class="text-sm font-semibold truncate text-gray-700">{{ emp.ten_nhan_vien }}</p>
                <p class="text-xs text-gray-400">{{ (new Date(emp.ngay_tao)).toLocaleDateString('vi-VN') }}</p>
              </div>
            </div>
            <div v-if="newEmps.length === 0" class="text-center text-gray-400 py-4 text-sm">Chưa có ai...</div>
          </div>
        </div>
      </div>

      <!-- Two columns: Checked-in + Not checked-in -->
      <div class="grid grid-cols-1 xl:grid-cols-2 gap-5">
        <!-- Đã check-in -->
        <div class="card">
          <div class="flex items-center justify-between mb-4">
            <h2 class="font-semibold text-gray-800 flex items-center gap-2">
              <span class="w-8 h-8 bg-emerald-100 rounded-lg flex items-center justify-center">
                <svg class="w-4 h-4 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
              </span>
              Đã check-in hôm nay
            </h2>
            <span class="bg-emerald-100 text-emerald-700 text-xs px-2.5 py-1 rounded-full font-semibold">{{ checkedIn.length }} người</span>
          </div>
          <div v-if="checkedIn.length === 0" class="text-center text-gray-300 py-8">
            <svg class="w-10 h-10 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            <p class="text-sm">Chưa có ai check-in</p>
          </div>
          <div v-else class="space-y-1 max-h-72 overflow-y-auto">
            <div v-for="r in checkedIn" :key="r.id"
              class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-gray-50 transition-colors">
              <div class="w-9 h-9 bg-gradient-to-br from-blue-400 to-indigo-500 rounded-xl flex items-center justify-center text-white font-bold text-sm flex-shrink-0 shadow-sm">
                {{ r.ten_nhan_vien?.[0]?.toUpperCase() }}
              </div>
              <div class="flex-1 min-w-0">
                <p class="text-sm font-semibold text-gray-700 truncate">{{ r.ten_nhan_vien }}</p>
                <p class="text-xs text-gray-400">{{ r.phong_ban || '—' }}</p>
              </div>
              <div class="text-right flex-shrink-0">
                <p class="text-sm font-mono font-bold text-emerald-600">{{ formatTime(r.check_in) }}</p>
                <span :class="badgeClass(r.trang_thai)" class="badge text-xs">{{ statusLabel(r.trang_thai) }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Chưa check-in -->
        <div class="card">
          <div class="flex items-center justify-between mb-4">
            <h2 class="font-semibold text-gray-800 flex items-center gap-2">
              <span class="w-8 h-8 bg-red-100 rounded-lg flex items-center justify-center">
                <svg class="w-4 h-4 text-red-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
              </span>
              Chưa check-in hôm nay
            </h2>
            <span class="bg-red-100 text-red-600 text-xs px-2.5 py-1 rounded-full font-semibold">{{ notCheckedIn.length }} người</span>
          </div>
          <div v-if="notCheckedIn.length === 0" class="text-center text-gray-300 py-8">
            <svg class="w-10 h-10 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            <p class="text-sm">Tất cả đã check-in 🎉</p>
          </div>
          <div v-else class="space-y-1 max-h-72 overflow-y-auto">
            <div v-for="emp in notCheckedIn" :key="emp.id"
              class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-gray-50 transition-colors">
              <div class="w-9 h-9 bg-gray-100 rounded-xl flex items-center justify-center text-gray-500 font-bold text-sm flex-shrink-0">
                {{ emp.ten_nhan_vien?.[0]?.toUpperCase() }}
              </div>
              <div class="flex-1 min-w-0">
                <p class="text-sm font-semibold text-gray-600 truncate">{{ emp.ten_nhan_vien }}</p>
                <p class="text-xs text-gray-400">{{ emp.phong_ban || '—' }}</p>
              </div>
              <span class="badge bg-red-100 text-red-600">Vắng</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Giao diện Nhân viên -->
    <div v-else class="space-y-6">
      <div class="bg-gradient-to-r from-blue-600 to-indigo-700 rounded-3xl p-8 text-white shadow-xl">
        <h1 class="text-3xl font-bold mb-2">Chào buổi sáng, {{ user.ten_nhan_vien }}! 👋</h1>
        <p class="text-blue-100 opacity-90">Chúc bạn một ngày làm việc hiệu quả và tràn đầy năng lượng.</p>
        <div class="mt-8 flex gap-4">
          <router-link to="/cham-cong" class="bg-white text-blue-700 px-6 py-3 rounded-xl font-bold shadow-lg hover:bg-blue-50 transition-all flex items-center gap-2">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            Điểm danh ngay
          </router-link>
          <router-link to="/bao-cao" class="bg-blue-500/30 backdrop-blur-md text-white border border-blue-400/30 px-6 py-3 rounded-xl font-bold hover:bg-blue-500/40 transition-all">
            Xem báo cáo tháng
          </router-link>
        </div>
      </div>
      
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="card bg-white/60 backdrop-blur-sm border-dashed border-2 flex flex-col items-center justify-center py-12 text-gray-400">
          <div class="w-16 h-16 bg-gray-50 rounded-full flex items-center justify-center mb-4">
             <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
          </div>
          <p class="text-sm">Thông tin tổng quan công ty chỉ dành cho Quản trị viên.</p>
        </div>
        <div class="card flex flex-col justify-center p-8 bg-blue-50/50 border-none">
          <h3 class="font-bold text-gray-800 mb-2">Lưu ý bảo mật</h3>
          <p class="text-sm text-gray-500 leading-relaxed">Vui lòng không chia sẻ tài khoản đăng nhập của bạn với người khác. Nếu phát hiện dấu hiệu bất thường, hãy báo ngay cho phòng IT.</p>
        </div>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { dashboardAPI, attendanceAPI } from '../services/api'

const user = computed(() => {
  try { return JSON.parse(localStorage.getItem('user') || '{}') }
  catch { return {} }
})
const isAdmin = computed(() => user.value.role === 'admin')
import { Line } from 'vue-chartjs'
import { Chart as ChartJS, Title, Tooltip, Legend, LineElement, PointElement, CategoryScale, LinearScale, Filler } from 'chart.js'

ChartJS.register(Title, Tooltip, Legend, LineElement, PointElement, CategoryScale, LinearScale, Filler)

const loading = ref(true)
const checkedIn = ref([])
const notCheckedIn = ref([])
const newEmps = ref([])
const chartData = ref(null)
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  tension: 0.4, // Tạo đường cong mềm mại
  interaction: {
    intersect: false,
    mode: 'index',
  },
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: 'rgba(255, 255, 255, 0.95)',
      titleColor: '#1e293b',
      bodyColor: '#1e293b',
      borderColor: '#e2e8f0',
      borderWidth: 1,
      padding: 12,
      boxPadding: 6,
      usePointStyle: true,
      callbacks: {
        labelColor: () => ({
          borderColor: '#4f46e5',
          backgroundColor: '#4f46e5',
        })
      }
    }
  },
  scales: {
    y: {
      beginAtZero: true,
      ticks: { precision: 0, color: '#94a3b8' },
      grid: { color: '#f1f5f9', drawBorder: false }
    },
    x: {
      ticks: { color: '#94a3b8' },
      grid: { display: false, drawBorder: false }
    }
  }
}

const stats = ref([
  {
    label: 'Tổng nhân viên', value: 0, key: 'tong_nhan_vien',
    bg: 'bg-blue-50', iconColor: 'text-blue-500',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z"/></svg>`
  },
  {
    label: 'Đang làm hôm nay', value: 0, key: 'dang_lam_hom_nay',
    bg: 'bg-emerald-50', iconColor: 'text-emerald-500',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>`
  },
  {
    label: 'Nghỉ hôm nay', value: 0, key: 'nghi_hom_nay',
    bg: 'bg-rose-50', iconColor: 'text-rose-500',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>`
  },
  {
    label: 'Tổng giờ làm', value: '0h', key: 'tong_gio_hom_nay',
    bg: 'bg-violet-50', iconColor: 'text-violet-500',
    icon: `<svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>`
  },
])

function formatTime(dt) {
  if (!dt) return '—'
  return new Date(dt).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
}

function badgeClass(status) {
  const map = {
    normal: 'bg-emerald-100 text-emerald-700',
    late: 'bg-red-100 text-red-700',
    early_out: 'bg-orange-100 text-orange-700',
    late_early: 'bg-red-600 text-white',
  }
  return map[status] || 'bg-gray-100 text-gray-600'
}

function statusLabel(status) {
  return { normal: 'Đúng giờ', late: 'Bất thường', early_out: 'Về sớm', late_early: 'Bất thường & về sớm' }[status] || status
}

async function loadData() {
  if (!isAdmin.value) {
    loading.value = false
    return
  }
  loading.value = true
  try {
    const [dashRes, ciRes, nciRes, chartRes, empRes] = await Promise.all([
      dashboardAPI.stats(),
      attendanceAPI.checkedIn(),
      attendanceAPI.notCheckedIn(),
      dashboardAPI.chartData(),
      dashboardAPI.newEmployees()
    ])
    checkedIn.value = ciRes.data
    notCheckedIn.value = nciRes.data
    newEmps.value = empRes.data

    chartData.value = {
      labels: chartRes.data.labels,
      datasets: [{
        label: 'Số người chấm công',
        borderColor: '#4f46e5',
        borderWidth: 3,
        pointBackgroundColor: '#fff',
        pointBorderColor: '#4f46e5',
        pointBorderWidth: 2,
        pointRadius: 4,
        pointHoverRadius: 6,
        fill: true,
        backgroundColor: (context) => {
          const chart = context.chart;
          const {ctx, chartArea} = chart;
          if (!chartArea) return null;
          const gradient = ctx.createLinearGradient(0, chartArea.bottom, 0, chartArea.top);
          gradient.addColorStop(0, 'rgba(79, 70, 229, 0.05)');
          gradient.addColorStop(1, 'rgba(79, 70, 229, 0.25)');
          return gradient;
        },
        data: chartRes.data.data
      }]
    }

    const gio = Number(dashRes.data.tong_gio_hom_nay || 0).toFixed(1)
    stats.value[0].value = dashRes.data.tong_nhan_vien
    stats.value[1].value = dashRes.data.dang_lam_hom_nay
    stats.value[2].value = dashRes.data.nghi_hom_nay
    stats.value[3].value = `${gio}h`
  } catch (e) {
    console.error('Dashboard error:', e)
  } finally {
    loading.value = false
  }
}

onMounted(loadData)
</script>
