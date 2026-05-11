from fastapi import APIRouter, HTTPException
from app.schemas.auth import LoginRequest, LoginResponse, ResetPasswordRequest, ChangePasswordRequest
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest):
    try:
        return auth_service.login(data)
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))


@router.post("/reset-password")
def reset_password(data: ResetPasswordRequest):
    try:
        auth_service.reset_password(data.employee_id, data.new_password)
        return {"message": "Đặt lại mật khẩu thành công"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/change-password")
def change_password(data: ChangePasswordRequest):
    try:
        auth_service.change_password(data)
        return {"message": "Đổi mật khẩu thành công"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
