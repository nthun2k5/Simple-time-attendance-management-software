import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 10000,
})

// Auth
export const authAPI = {
  login: (data) => api.post('/auth/login', data),
  resetPassword: (data) => api.post('/auth/reset-password', data),
  changePassword: (data) => api.post('/auth/change-password', data),
}

// Employees
export const employeeAPI = {
  list: (params) => api.get('/employees/', { params }),
  getById: (id) => api.get(`/employees/${id}`),
  create: (data) => api.post('/employees/', data),
  update: (id, data) => api.put(`/employees/${id}`, data),
  delete: (id) => api.delete(`/employees/${id}`),
  departments: () => api.get('/employees/departments'),
  countActive: () => api.get('/employees/count-active'),
}

// Attendance
export const attendanceAPI = {
  checkIn: (employee_id) => api.post('/attendance/check-in', { employee_id }),
  checkOut: (employee_id) => api.post('/attendance/check-out', { employee_id }),
  history: (params) => api.get('/attendance/history', { params }),
  today: (id) => api.get(`/attendance/today/${id}`),
  notCheckedIn: () => api.get('/attendance/today/not-checked-in'),
  checkedIn: () => api.get('/attendance/today/checked-in'),
  checkedOut: () => api.get('/attendance/today/checked-out'),
  notCheckedOut: () => api.get('/attendance/today/not-checked-out'),
  exportExcel: (params) => api.get('/attendance/export', { params, responseType: 'blob' }),
}

// Report
export const reportAPI = {
  personal: (params) => api.get('/report/me', { params }),
  all: (params) => api.get('/report/all', { params }),
}

// Dashboard
export const dashboardAPI = {
  stats: () => api.get('/dashboard/'),
  chartData: () => api.get('/dashboard/chart-data'),
  newEmployees: () => api.get('/dashboard/new-employees'),
}

// Shifts
export const shiftAPI = {
  list: () => api.get('/shifts/'),
  create: (data) => api.post('/shifts/', data),
  assign: (data) => api.post('/shifts/assign', data),
  getEmployeeShifts: (id) => api.get(`/shifts/${id}/employee`),
}

// Departments
export const departmentAPI = {
  list: () => api.get('/departments/'),
  create: (data) => api.post('/departments/', data),
  update: (id, data) => api.put(`/departments/${id}`, data),
  delete: (id) => api.delete(`/departments/${id}`),
}

export default api
