import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: () => import('../pages/LoginPage.vue'), meta: { public: true } },
  { path: '/dashboard', component: () => import('../pages/DashboardPage.vue') },
  { path: '/nhan-vien', component: () => import('../pages/EmployeePage.vue') },
  { path: '/cham-cong', component: () => import('../pages/AttendancePage.vue') },
  { path: '/bao-cao', component: () => import('../pages/ReportPage.vue') },
  { path: '/phong-ban', component: () => import('../pages/DepartmentPage.vue') },
  { path: '/tai-khoan', component: () => import('../pages/AccountPage.vue') },
  { path: '/nghi-phep', component: () => import('../pages/LeavePage.vue') },
  { path: '/:pathMatch(.*)*', redirect: '/dashboard' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const user = localStorage.getItem('user')
  if (!to.meta.public && !user) {
    next('/login')
  } else {
    next()
  }
})

export default router
