# Hệ Thống Quản Lý Chấm Công Nhân Sự (HR & Attendance System)

![Vue](https://img.shields.io/badge/Vue.js-3.0-4FC08D?logo=vuedotjs)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15.0-336791?logo=postgresql)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.0-38B2AC?logo=tailwindcss)

Phần mềm Quản lý Chấm công Nhân sự được thiết kế với giao diện hiện đại (Modern UI/UX) và kiến trúc API linh hoạt. Giúp doanh nghiệp quản lý thời gian làm việc của nhân sự một cách tự động, chính xác và trực quan.

## ✨ Tính Năng Nổi Bật (Features)

1. **Dashboard Trực Quan:** Bảng điều khiển dành cho Admin hiển thị tổng số nhân viên, số lượng check-in/out thực tế, biểu đồ chấm công 7 ngày gần nhất và danh sách đi muộn/về sớm.
2. **Quản Lý Nhân Sự Toàn Diện:** Thêm, sửa, xoá nhân sự. Tự động sinh mã nhân viên và tài khoản đăng nhập. Quản lý nhân viên theo Phòng Ban.
3. **Chấm Công Theo Ca (Shift-based):** Hỗ trợ khai báo ca làm việc. Tính toán thời gian đi muộn, về sớm tự động dựa trên cấu hình ca.
4. **Báo Cáo & Thống Kê:** Tổng hợp số ngày đi làm, tổng giờ làm, số lần đi muộn theo tuần/tháng.
5. **Xuất Excel:** Hỗ trợ xuất dữ liệu lịch sử chấm công ra file Excel (`.xlsx`) để HR dễ dàng tính lương.
6. **Tài Khoản Cá Nhân:** Nhân viên tự đăng nhập để điểm danh, đổi mật khẩu và xem báo cáo/thống kê của riêng mình.

---

## 🏗 Kiến Trúc Hệ Thống (Architecture)

Hệ thống được chia làm 2 phần độc lập (Client - Server):

### 1. Backend (Python + FastAPI)
Cấu trúc theo mô hình `Router - Service - Repository`:
* **`app/api/`**: Nơi tiếp nhận HTTP Request, validate dữ liệu (bằng Pydantic) và gọi Service.
* **`app/services/`**: Chứa logic nghiệp vụ phức tạp (Tính toán giờ làm, kiểm tra trễ giờ).
* **`app/repositories/`**: Chứa các câu lệnh SQL giao tiếp trực tiếp với cơ sở dữ liệu PostgreSQL.

### 2. Frontend (Vue 3 + TailwindCSS)
Thiết kế theo dạng SPA (Single Page Application):
* **`src/pages/`**: Các trang chức năng (Login, Dashboard, Chấm công, Báo cáo, Tài khoản).
* **`src/components/`**: Các module giao diện dùng chung (như `AppLayout.vue`).
* **`src/services/`**: Nơi khai báo Axios để gọi API (chia thành `authAPI`, `employeeAPI`,...).

---

## 🚀 Hướng Dẫn Cài Đặt & Khởi Chạy (Setup Guide)

### Yêu cầu hệ thống:
* Python 3.9+
* Node.js 16+
* PostgreSQL 13+

### Bước 1: Thiết lập Database
1. Tạo một database mới trong PostgreSQL (Ví dụ: `pmql_nhan_su`).
2. Chạy đoạn script trong file `database/init.sql` để khởi tạo các bảng (tables).
3. Đảm bảo cấu hình kết nối database trong file `backend/app/core/database.py` trỏ đúng vào database vừa tạo.

### Bước 2: Khởi chạy Backend
Mở terminal và trỏ vào thư mục `backend/`:
```bash
# Cài đặt thư viện
pip install -r requirements.txt

# Chạy server FastAPI (Cổng mặc định: 8000)
python -m uvicorn main:app --reload --port 8000
```
*Tài liệu API tự động (Swagger UI) sẽ có mặt tại: `http://localhost:8000/docs`*

### Bước 3: Khởi chạy Frontend
Mở một terminal mới và trỏ vào thư mục `frontend/`:
```bash
# Cài đặt thư viện Node
npm install

# Khởi chạy giao diện (Cổng mặc định: 5173)
npm run dev
```

---

## 📚 Tài Liệu Bổ Sung

* Xem [Danh sách chức năng chi tiết (chuc_nang.md)](./chuc_nang.md)
* Xem [Cơ chế xử lý lỗi (exceptions.md)](./exceptions.md)
