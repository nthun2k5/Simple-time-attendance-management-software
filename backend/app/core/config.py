import os
from pathlib import Path

# Xác định đường dẫn file .env
BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_file = BASE_DIR / ".env"

# 1. Kiểm tra sự tồn tại của file .env
if not env_file.exists():
    raise RuntimeError(f"LỖI: Không tìm thấy file cấu hình .env tại {env_file}. Vui lòng tạo file .env từ template.")

# 2. Load .env manually
with open(env_file) as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, _, val = line.partition("=")
            os.environ.setdefault(key.strip(), val.strip())

# 3. Kiểm tra và lấy các biến môi trường (Bắt buộc)
def get_env_required(var_name: str) -> str:
    val = os.getenv(var_name)
    if not val:
        raise RuntimeError(f"LỖI: Biến môi trường '{var_name}' chưa được định nghĩa trong file .env")
    return val

try:
    DB_HOST = get_env_required("DB_HOST")
    DB_PORT = get_env_required("DB_PORT")
    DB_NAME = get_env_required("DB_NAME")
    DB_USER = get_env_required("DB_USER")
    DB_PASS = get_env_required("DB_PASSWORD") # Khớp với DB_PASSWORD trong .env
except RuntimeError as e:
    # Re-raise để dừng chương trình ngay lập tức
    raise e

DATABASE_URL = f"host={DB_HOST} port={DB_PORT} dbname={DB_NAME} user={DB_USER} password={DB_PASS}"

# Các cấu hình khác
GIO_VAO_CHUAN = os.getenv("GIO_VAO_CHUAN", "08:00")
GIO_RA_CHUAN = os.getenv("GIO_RA_CHUAN", "17:00")
DEFAULT_PASSWORD = os.getenv("DEFAULT_PASSWORD", "123456")
