# Bảng Phân Tích Chức Năng - Hệ Thống Quản Lý Chấm Công Nhân Sự

Hệ thống được thiết kế dành cho hai nhóm người dùng chính: **Quản trị viên (Admin)** và **Nhân viên (User)**. 

## 1. Phân Hệ Người Dùng Chung (Common)

- **Đăng nhập Hệ thống:** Người dùng đăng nhập bằng `username` (mặc định là mã nhân viên) và `password`. Hệ thống kiểm tra quyền (role) để điều hướng phù hợp.
- **Tài khoản cá nhân:** 
  - Xem thông tin chi tiết: Mã nhân viên, Họ tên, Phòng ban, Vai trò.
  - Đổi mật khẩu: Yêu cầu xác nhận mật khẩu cũ và nhập mật khẩu mới.
- **Đăng xuất:** Xoá phiên đăng nhập và trở về trang Login.

## 2. Phân Hệ Quản Trị Viên (Admin)

### 2.1. Quản lý Nhân sự
- **Xem danh sách nhân viên:** Hiển thị toàn bộ nhân viên, mã nhân viên, phòng ban, ca làm việc mặc định.
- **Thêm nhân viên mới:** Tạo nhân viên, hệ thống tự động sinh `mã nhân viên` (nếu không nhập) theo thời gian, và tự động tạo tài khoản đăng nhập (password mặc định: `123456`).
- **Sửa / Xoá nhân viên:** Cập nhật thông tin phòng ban, họ tên hoặc khoá tài khoản. Xoá nhân viên khỏi hệ thống.

### 2.2. Quản lý Phòng Ban
- **Danh sách phòng ban:** Hiển thị danh mục các phòng ban trong công ty.
- **Thêm / Sửa / Xóa phòng ban:** Quản lý sơ đồ tổ chức, gán phòng ban cho nhân viên.

### 2.3. Dashboard (Bảng điều khiển)
- **Thống kê tổng quan:** Số lượng tổng nhân viên, số người đi làm hôm nay, số người nghỉ, và tổng số giờ làm trong ngày.
- **Biểu đồ chấm công:** Hiển thị trực quan (Bar chart) số lượng người check-in trong 7 ngày gần nhất.
- **Danh sách theo dõi:**
  - Danh sách nhân sự mới tham gia.
  - Danh sách nhân viên **Đã check-in** và **Chưa check-in** trong ngày hôm nay. (Không bao gồm admin).

### 2.4. Báo Cáo & Thống Kê
- **Báo cáo tổng hợp:** Hiển thị bảng tổng kết số ngày đi làm, tổng giờ làm, số lần đi muộn của toàn bộ nhân sự trong khoảng thời gian tuỳ chọn.
- **Lịch sử chấm công:** Xem chi tiết giờ vào / giờ ra của từng cá nhân theo từng ngày.
- **Xuất Excel:** Hỗ trợ xuất dữ liệu lịch sử chấm công ra file `.xlsx` phục vụ tính lương.

## 3. Phân Hệ Nhân Viên (User)

### 3.1. Chấm Công (Attendance)
- **Check-in (Giờ vào):** Ghi nhận thời gian bắt đầu làm việc. Hệ thống so sánh với ca làm việc được gán để xác định trạng thái `Đúng giờ` hay `Muộn`.
- **Check-out (Giờ ra):** Ghi nhận thời gian kết thúc. Tính toán tổng số giờ làm việc trong ngày. Xác định trạng thái về sớm.
  *(Ràng buộc: 1 ngày chỉ check-in 1 lần, không thể check-out nếu chưa check-in, không thể check-out 2 lần).*

### 3.2. Báo Cáo Cá Nhân
- **Dashboard cá nhân:** Xem lời chào, nhắc nhở bảo mật, và số liệu thống kê của riêng mình.
- **Lịch sử cá nhân:** Tra cứu lại giờ vào/ra, tổng giờ làm, số lần đi muộn/về sớm của chính mình theo tuần/tháng.

---
*Tài liệu được trích xuất từ mã nguồn phần mềm.*
