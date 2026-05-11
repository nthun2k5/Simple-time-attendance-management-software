from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, employees, attendance, report, dashboard, departments, shifts, leave
from app.core.database import check_db_connection

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Kiểm tra kết nối DB khi khởi động
    check_db_connection()
    yield

app = FastAPI(
    title="Hệ thống Quản lý Chấm công Nhân sự",
    description="API quản lý chấm công nhân viên",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(employees.router)
app.include_router(attendance.router)
app.include_router(report.router)
app.include_router(dashboard.router)
app.include_router(departments.router)
app.include_router(shifts.router)
app.include_router(leave.router)


@app.get("/")
def root():
    return {"message": "PMQL Nhân sự API đang hoạt động"}
