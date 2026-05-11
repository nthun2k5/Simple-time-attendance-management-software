# Simple Time Attendance Management System 🕒
## Hệ Thống Quản Lý Chấm Công Đơn Giản

[![Vietnamese](https://img.shields.io/badge/Language-Vietnamese-red.svg)](#tiếng-việt)
[![English](https://img.shields.io/badge/Language-English-blue.svg)](#english)

---

<div id="english"></div>

# English

A modern HR and Attendance Management System designed with a focus on ease of use, performance, and automation. Built with FastAPI and Vue 3.

## 🚀 Overview
This project provides a comprehensive solution for managing employee attendance, shifts, and reports. It features a modern UI/UX and a robust API architecture, making it suitable for small to medium-sized enterprises.

## ✨ Key Features
- **📊 Interactive Dashboard:** Real-time statistics, attendance charts, and summary cards for HR administrators.
- **👥 Employee Management:** Full CRUD operations for employees, automated ID generation, and department categorization.
- **🕒 Shift Management:** Support for multiple shifts (Morning, Afternoon, Full-day) with automatic late/early calculations.
- **📅 Attendance Tracking:** Automated check-in/check-out logs with status monitoring (normal, late, early leave).
- **📝 Reporting:** Weekly and monthly summaries of working hours and attendance history.
- **📥 Excel Export:** Export attendance data to `.xlsx` files for payroll processing.
- **🔐 Personal Accounts:** Secure login for employees to track their own records and update profiles.

## 🛠 Tech Stack
- **Frontend:** [Vue 3](https://vuejs.org/), [Vite](https://vitejs.dev/), [TailwindCSS](https://tailwindcss.com/), [Chart.js](https://www.chartjs.org/)
- **Backend:** [FastAPI](https://fastapi.tiangolo.com/), [Python 3.9+](https://www.python.org/)
- **Database:** [PostgreSQL 15+](https://www.postgresql.org/)
- **Authentication:** JWT (JSON Web Tokens) with Bcrypt hashing.

## 🏗 System Architecture
The system follows a decoupled Client-Server architecture:
- **Backend (FastAPI):** Implements the `Router - Service - Repository` pattern.
  - `app/api/`: Handles HTTP requests and schema validation (Pydantic).
  - `app/services/`: Contains business logic (calculations, rules).
  - `app/repositories/`: Direct database interaction using PostgreSQL.
- **Frontend (Vue 3):** Single Page Application (SPA) structure.
  - `src/pages/`: Main views (Login, Dashboard, Attendance, etc.).
  - `src/components/`: Reusable UI components.
  - `src/services/`: API communication layer using Axios.

## ⚙️ Installation & Setup
### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 13+

### Step 1: Database Setup
1. Create a database in PostgreSQL (e.g., `attendance_db`).
2. Execute the script in `database/init.sql` to initialize tables.
3. Update connection settings in `backend/app/core/database.py`.

### Step 2: Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```
*API Documentation available at: `http://localhost:8000/docs`*

### Step 3: Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

---

<div id="tiếng-việt"></div>

# Tiếng Việt

Phần mềm Quản lý Chấm công Nhân sự được thiết kế với giao diện hiện đại (Modern UI/UX) và kiến trúc API linh hoạt. Giúp doanh nghiệp quản lý thời gian làm việc của nhân sự một cách tự động, chính xác và trực quan.

## 🚀 Tổng quan
Dự án này cung cấp một giải pháp toàn diện để quản lý việc chấm công, ca làm việc và báo cáo của nhân viên. Được xây dựng dựa trên FastAPI và Vue 3, hệ thống đảm bảo hiệu suất cao và trải nghiệm người dùng mượt mà.

## ✨ Tính Năng Nổi Bật
- **📊 Dashboard Trực Quan:** Hiển thị tổng số nhân viên, thống kê check-in/out thực tế và biểu đồ chấm công 7 ngày gần nhất.
- **👥 Quản Lý Nhân Sự:** Thêm, sửa, xoá nhân sự. Tự động sinh mã nhân viên và tài khoản. Quản lý theo Phòng Ban.
- **🕒 Chấm Công Theo Ca:** Hỗ trợ khai báo nhiều ca (Sáng, Chiều, Hành chính). Tự động tính toán đi muộn/về sớm.
- **📅 Theo Dõi Chấm Công:** Ghi nhận lịch sử check-in/out với các trạng thái tương ứng (bình thường, muộn, về sớm).
- **📝 Báo Cáo & Thống Kê:** Tổng hợp số ngày đi làm, tổng giờ làm theo tuần/tháng.
- **📥 Xuất Excel:** Hỗ trợ xuất dữ liệu ra file Excel (`.xlsx`) để HR dễ dàng tính lương.
- **🔐 Tài Khoản Cá Nhân:** Nhân viên tự đăng nhập để điểm danh, xem báo cáo và quản lý thông tin cá nhân.

## 🛠 Công Nghệ Sử Dụng
- **Frontend:** [Vue 3](https://vuejs.org/), [Vite](https://vitejs.dev/), [TailwindCSS](https://tailwindcss.com/), [Chart.js](https://www.chartjs.org/)
- **Backend:** [FastAPI](https://fastapi.tiangolo.com/), [Python 3.9+](https://www.python.org/)
- **Database:** [PostgreSQL 15+](https://www.postgresql.org/)
- **Xác thực:** JWT (JSON Web Tokens) kết hợp mã hóa Bcrypt.

## 🏗 Kiến Trúc Hệ Thống
Hệ thống được chia làm 2 phần độc lập (Client - Server):
- **Backend (FastAPI):** Cấu trúc theo mô hình `Router - Service - Repository`.
  - `app/api/`: Tiếp nhận HTTP Request và validate dữ liệu.
  - `app/services/`: Chứa logic nghiệp vụ (Tính toán giờ làm, kiểm tra trễ).
  - `app/repositories/`: Giao tiếp trực tiếp với PostgreSQL.
- **Frontend (Vue 3):** Thiết kế theo dạng SPA (Single Page Application).
  - `src/pages/`: Các trang chức năng (Login, Dashboard, Chấm công...).
  - `src/components/`: Các module giao diện dùng chung.
  - `src/services/`: Khai báo Axios để gọi API.

## ⚙️ Cài Đặt & Khởi Chạy
### Yêu cầu hệ thống
- Python 3.9+
- Node.js 16+
- PostgreSQL 13+

### Bước 1: Thiết lập Database
1. Tạo một database mới trong PostgreSQL (Ví dụ: `pmql_nhan_su`).
2. Chạy script trong file `database/init.sql` để khởi tạo các bảng.
3. Cấu hình kết nối trong file `backend/app/core/database.py`.

### Bước 2: Chạy Backend
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```
*Tài liệu API tự động (Swagger UI): `http://localhost:8000/docs`*

### Bước 3: Chạy Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 📚 Resources / Tài liệu bổ sung
- [Detailed Features / Danh sách chức năng](./doc/chuc_nang.md)
- [Error Handling / Xử lý lỗi](./doc/exceptions.md)
- [Setup Guide / Hướng dẫn cài đặt chi tiết](./doc/SETUP.md)

---
*Developed with ❤️ for efficient HR management.*
