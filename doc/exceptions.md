# Tài Liệu: Danh Sách Exception và Cách Xử Lý trong Hệ Thống

Hệ thống quản lý nhân sự sử dụng mô hình bắt lỗi (Exception Handling) đồng bộ từ Backend (FastAPI) xuống Frontend (Vue/Axios).

## 1. Cơ Chế Xử Lý Lỗi Chung (Global Exception Handling)

### Backend (FastAPI)
- Các lỗi logic nghiệp vụ được quăng ra (throw) dưới dạng `ValueError` tại tầng Repository hoặc Service.
- Tầng Controller (API Routes) sẽ dùng khối `try...except` để bắt `ValueError` và chuyển đổi thành `HTTPException` với mã trạng thái HTTP tương ứng (400, 401, 404).

### Frontend (Vue 3 + Axios)
- Tại Frontend, các lời gọi API trả về lỗi (Status Code >= 400) sẽ được bắt trong khối `catch (err)` của các hàm `async/await`.
- Thông báo lỗi chi tiết được lấy từ `err.response.data.detail` và hiển thị trực tiếp lên giao diện cho người dùng (thông qua chữ màu đỏ hoặc Toast notification).

---

## 2. Các Lỗi Phổ Biến (Exceptions) và Cách Xử Lý

### 2.1. Lỗi Xác Thực & Phân Quyền (Authentication)
| Trạng thái | Mã Lỗi (HTTP) | Thông báo lỗi (Detail) | Cách xử lý (Backend -> Frontend) |
| :--- | :--- | :--- | :--- |
| **Sai mật khẩu / Username** | `401 Unauthorized` | *"Sai tên đăng nhập hoặc mật khẩu"* | Form đăng nhập báo lỗi. Yêu cầu nhập lại. |
| **Đổi mật khẩu sai** | `400 Bad Request` | *"Mật khẩu hiện tại không đúng"* | Báo lỗi ngay tại giao diện Đổi mật khẩu. |

### 2.2. Lỗi Nghiệp Vụ Chấm Công (Attendance Logic)
Đây là các lỗi liên quan đến hành vi điểm danh của nhân viên, được ràng buộc nghiêm ngặt để đảm bảo tính toàn vẹn dữ liệu.

| Trường hợp | Mã Lỗi (HTTP) | Thông báo lỗi (Detail) | Cách xử lý |
| :--- | :--- | :--- | :--- |
| **Check-in nhiều lần** | `400 Bad Request` | *"Nhân viên đã check-in hôm nay"* | Ẩn nút Check-in trên UI, nếu cố tình gọi API sẽ bị chặn và thông báo lỗi. |
| **Check-out khi chưa vào** | `400 Bad Request` | *"Nhân viên chưa check-in hôm nay"* | Yêu cầu phải Check-in trước. |
| **Check-out nhiều lần** | `400 Bad Request` | *"Nhân viên đã check-out hôm nay"* | Ẩn nút Check-out trên UI. |

### 2.3. Lỗi Quản Lý Dữ Liệu (Data Management)
| Trường hợp | Mã Lỗi (HTTP) | Thông báo lỗi (Detail) | Cách xử lý |
| :--- | :--- | :--- | :--- |
| **Không tìm thấy bản ghi** | `404 Not Found` | *"Không tìm thấy nhân viên / phòng ban"* | Trả về 404, Frontend điều hướng về trang chủ hoặc xoá dòng lỗi trên UI. |
| **Lỗi khoá ngoại (Foreign Key)** | `500 Server Error` | Lỗi DB (psycopg2) | Cần bắt thêm ngoại lệ SQL để báo: *"Không thể xoá phòng ban vì đang có nhân viên"* (Đề xuất nâng cấp). |

---

## 3. Demo Code Bắt Lỗi Mẫu

**Mẫu ở Backend (Python):**
```python
@router.post("/check-in")
def check_in(data: CheckInRequest):
    try:
        result = attendance_service.check_in(data.employee_id)
        return result
    except ValueError as e:
        # Chuyển đổi ValueError thành HTTP 400 Bad Request
        raise HTTPException(status_code=400, detail=str(e))
```

**Mẫu ở Frontend (JavaScript):**
```javascript
async function handleCheckIn() {
  try {
    await attendanceAPI.checkIn(user.value.employee_id);
    successMsg.value = 'Check-in thành công!';
  } catch (err) {
    // Lấy thông báo lỗi từ backend và gán lên UI
    errorMsg.value = err.response?.data?.detail || 'Có lỗi xảy ra!';
  }
}
```
