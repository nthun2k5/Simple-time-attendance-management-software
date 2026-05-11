# Hệ thống Quản lý Chấm công Nhân sự

## Cách chạy

### 1. Chuẩn bị Database (PostgreSQL)

```bash
psql -U postgres -c "CREATE DATABASE pmql_nhansu;"
psql -U postgres -d pmql_nhansu -f database/init.sql
```

### 2. Chạy Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Backend chạy tại: http://localhost:8000
Docs API: http://localhost:8000/docs

### 3. Chạy Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend chạy tại: http://localhost:5173

## Đăng nhập mặc định

| Username | Password | Role       |
|----------|----------|------------|
| admin    | admin123 | Quản trị   |

Mật khẩu mặc định nhân viên mới: `123456`

## Cấu trúc dự án

```
PMQL Nhan Su/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── app/
│       ├── api/       (auth, employees, attendance, report, dashboard, shifts)
│       ├── services/  (business logic)
│       ├── repositories/ (database queries)
│       ├── schemas/   (Pydantic models)
│       └── core/      (config, database)
├── frontend/
│   └── src/
│       ├── pages/     (Login, Dashboard, Employee, Attendance, Report)
│       ├── components/ (AppLayout)
│       ├── router/
│       └── services/  (api.js)
└── database/
    └── init.sql
```
