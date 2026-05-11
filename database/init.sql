-- =============================================
-- HỆ THỐNG QUẢN LÝ CHẤM CÔNG NHÂN SỰ
-- Database initialization script
-- =============================================

CREATE TABLE IF NOT EXISTS departments (
    id SERIAL PRIMARY KEY,
    ten_phong_ban VARCHAR(100) UNIQUE NOT NULL,
    mo_ta TEXT DEFAULT ''
);

CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    ma_nhan_vien VARCHAR(20) UNIQUE NOT NULL,
    ten_nhan_vien VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department_id INTEGER REFERENCES departments(id) ON DELETE SET NULL,
    chuc_vu VARCHAR(100) DEFAULT '',
    trang_thai VARCHAR(20) DEFAULT 'active',
    ngay_tao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE IF NOT EXISTS accounts (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id) ON DELETE CASCADE,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'user',
    is_active BOOLEAN DEFAULT TRUE,
    ngay_tao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS shifts (
    id SERIAL PRIMARY KEY,
    ten_ca VARCHAR(50) NOT NULL,
    gio_bat_dau TIME NOT NULL,
    gio_ket_thuc TIME NOT NULL
);

CREATE TABLE IF NOT EXISTS employee_shifts (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id) ON DELETE CASCADE,
    shift_id INTEGER REFERENCES shifts(id) ON DELETE CASCADE,
    UNIQUE(employee_id, shift_id)
);

CREATE TABLE IF NOT EXISTS attendance (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id) ON DELETE CASCADE,
    ngay DATE NOT NULL DEFAULT CURRENT_DATE,
    check_in TIMESTAMP,
    check_out TIMESTAMP,
    tong_gio NUMERIC(5,2) DEFAULT 0,
    trang_thai VARCHAR(30) DEFAULT 'normal',
    ghi_chu TEXT DEFAULT '',
    UNIQUE(employee_id, ngay)
);

CREATE TABLE IF NOT EXISTS activity_logs (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id) ON DELETE SET NULL,
    action VARCHAR(255) NOT NULL,
    details TEXT DEFAULT '',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Default shifts
INSERT INTO shifts (ten_ca, gio_bat_dau, gio_ket_thuc) VALUES
    ('Ca sáng', '08:00', '12:00'),
    ('Ca chiều', '13:00', '17:00'),
    ('Ca hành chính', '08:00', '17:00')
ON CONFLICT DO NOTHING;

-- Default departments
INSERT INTO departments (ten_phong_ban, mo_ta) VALUES
    ('IT', 'Phòng Công nghệ thông tin'),
    ('Nhân sự', 'Phòng Hành chính - Nhân sự'),
    ('Kế toán', 'Phòng Kế toán - Tài chính')
ON CONFLICT DO NOTHING;

-- Default admin employee
INSERT INTO employees (ma_nhan_vien, ten_nhan_vien, email, department_id, chuc_vu, trang_thai)
VALUES ('ADMIN001', 'Quản trị viên', 'admin@company.com', 1, 'Quản trị', 'active')
ON CONFLICT (ma_nhan_vien) DO NOTHING;

-- Default admin account (password: 123456)
INSERT INTO accounts (employee_id, username, password_hash, role, is_active)
VALUES (
    (SELECT id FROM employees WHERE ma_nhan_vien = 'ADMIN001'),
    'admin',
    '$2b$12$WCeNU4VhlDKO3c/TTIxt/uIpFAAVnt0JNRKk9z0UQu2Bkaw/2Z7tC',
    'admin',
    TRUE
)
ON CONFLICT (username) DO NOTHING;
