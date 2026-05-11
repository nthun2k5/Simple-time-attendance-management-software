<template>
  <AppLayout>
    <div class="space-y-6">
      <div class="flex justify-between items-center flex-wrap gap-4">
        <div>
          <h1 class="text-2xl font-bold text-gray-800">Quản lý Phòng ban</h1>
          <p class="text-gray-500 text-sm mt-1">Danh mục các phòng ban trong công ty</p>
        </div>
        <button @click="openModal()" class="btn-primary flex items-center gap-2 shadow-md hover:shadow-lg transition-all">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"/></svg>
          Thêm phòng ban
        </button>
      </div>

      <div class="card p-0 overflow-hidden shadow-sm">
        <div v-if="loading" class="text-center py-12 text-gray-400">
          <svg class="animate-spin h-8 w-8 mx-auto mb-4" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
          Đang tải dữ liệu...
        </div>
        <table v-else class="w-full text-left">
          <thead>
            <tr class="bg-gray-50 border-b border-gray-100">
              <th class="py-4 px-6 font-semibold text-gray-600 w-16 text-center">ID</th>
              <th class="py-4 px-6 font-semibold text-gray-600">Tên phòng ban</th>
              <th class="py-4 px-6 font-semibold text-gray-600">Mô tả</th>
              <th class="py-4 px-6 font-semibold text-gray-600 w-32 text-center">Thao tác</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-100">
            <tr v-if="departments.length === 0">
              <td colspan="4" class="text-center py-8 text-gray-400">Không có phòng ban nào.</td>
            </tr>
            <tr v-for="d in departments" :key="d.id" class="hover:bg-blue-50/30 transition-colors group">
              <td class="py-4 px-6 text-center text-gray-500 font-mono">{{ d.id }}</td>
              <td class="py-4 px-6 font-medium text-gray-800">{{ d.ten_phong_ban }}</td>
              <td class="py-4 px-6 text-gray-500">{{ d.mo_ta || '--' }}</td>
              <td class="py-4 px-6">
                <div class="flex items-center justify-center gap-3 opacity-0 group-hover:opacity-100 transition-opacity">
                  <button @click="openModal(d)" class="text-blue-500 hover:text-blue-700 bg-blue-50 p-2 rounded-lg hover:bg-blue-100 transition-colors" title="Sửa">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
                  </button>
                  <button @click="deleteItem(d.id)" class="text-rose-500 hover:text-rose-700 bg-rose-50 p-2 rounded-lg hover:bg-rose-100 transition-colors" title="Xóa">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/></svg>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Modal -->
      <div v-if="showModal" class="fixed inset-0 bg-gray-900/40 backdrop-blur-sm flex items-center justify-center p-4 z-50">
        <div class="bg-white rounded-2xl shadow-xl w-full max-w-md overflow-hidden" @click.stop>
          <div class="px-6 py-4 border-b border-gray-100 flex justify-between items-center bg-gray-50/50">
            <h3 class="text-lg font-bold text-gray-800">{{ editingItem ? 'Sửa phòng ban' : 'Thêm phòng ban mới' }}</h3>
            <button @click="showModal = false" class="text-gray-400 hover:text-gray-600 bg-gray-100 hover:bg-gray-200 p-1.5 rounded-full transition-colors">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
            </button>
          </div>
          <form @submit.prevent="saveItem" class="p-6 space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Tên phòng ban <span class="text-rose-500">*</span></label>
              <input v-model="form.ten_phong_ban" type="text" required class="input-field" placeholder="VD: Kế toán"/>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Mô tả</label>
              <textarea v-model="form.mo_ta" class="input-field min-h-[100px]" placeholder="Chi tiết phòng (tùy chọn)"></textarea>
            </div>
            
            <div class="pt-4 flex justify-end gap-3 flex-wrap">
              <button type="button" @click="showModal = false" class="btn-secondary">Hủy</button>
              <button type="submit" :disabled="saving" class="btn-primary">{{ saving ? 'Đang lưu...' : 'Lưu thông tin' }}</button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </AppLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import AppLayout from '../components/AppLayout.vue'
import { departmentAPI } from '../services/api'

const departments = ref([])
const loading = ref(true)
const showModal = ref(false)
const saving = ref(false)
const editingItem = ref(null)

const form = ref({
  ten_phong_ban: '',
  mo_ta: ''
})

async function fetchRecords() {
  loading.value = true
  try {
    const res = await departmentAPI.list()
    departments.value = res.data
  } catch (error) {
    alert("Lỗi tải danh sách phòng ban")
  } finally {
    loading.value = false
  }
}

function openModal(item = null) {
  editingItem.value = item
  if (item) {
    form.value = { ...item }
  } else {
    form.value = { ten_phong_ban: '', mo_ta: '' }
  }
  showModal.value = true
}

async function saveItem() {
  saving.value = true
  try {
    if (editingItem.value) {
      await departmentAPI.update(editingItem.value.id, form.value)
    } else {
      await departmentAPI.create(form.value)
    }
    showModal.value = false
    fetchRecords()
  } catch (error) {
    alert(error.response?.data?.detail || "Lỗi lưu phòng ban. Vui lòng thử đổi tên.")
  } finally {
    saving.value = false
  }
}

async function deleteItem(id) {
  if (!confirm("Bạn có chắc chắn muốn xóa phòng ban này?")) return
  try {
    await departmentAPI.delete(id)
    fetchRecords()
  } catch (error) {
    alert("Xóa thất bại")
  }
}

onMounted(fetchRecords)
</script>
