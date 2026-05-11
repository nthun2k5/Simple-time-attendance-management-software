from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from typing import Optional
from datetime import date, datetime
import io
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from app.schemas.attendance import CheckInRequest, CheckOutRequest
from app.services import attendance_service

router = APIRouter(prefix="/attendance", tags=["attendance"])


@router.post("/check-in")
def check_in(data: CheckInRequest):
    try:
        record = attendance_service.check_in(data.employee_id)
        return {"message": "Check-in thành công", "data": dict(record)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/check-out")
def check_out(data: CheckOutRequest):
    try:
        record = attendance_service.check_out(data.employee_id)
        return {"message": "Check-out thành công", "data": dict(record)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/history")
def get_history(
    employee_id: Optional[int] = Query(None),
    from_date: Optional[date] = Query(None),
    to_date: Optional[date] = Query(None),
    trang_thai: Optional[str] = Query(None)
):
    records = attendance_service.get_history(employee_id, from_date, to_date, trang_thai)
    return [dict(r) for r in records]

@router.get("/today/not-checked-in")
def not_checked_in():
    return [dict(r) for r in attendance_service.get_not_checked_in_today()]


@router.get("/today/checked-in")
def checked_in():
    return [dict(r) for r in attendance_service.get_checked_in_today()]


@router.get("/today/checked-out")
def checked_out():
    return [dict(r) for r in attendance_service.get_checked_out_today()]


@router.get("/today/not-checked-out")
def not_checked_out():
    return [dict(r) for r in attendance_service.get_not_checked_out_today()]


@router.get("/today/{employee_id}")
def get_today(employee_id: int):
    record = attendance_service.get_today(employee_id)
    return dict(record) if record else {}


@router.get("/export")
def export_excel(
    employee_id: Optional[int] = Query(None),
    from_date: Optional[date] = Query(None),
    to_date: Optional[date] = Query(None)
):
    records = attendance_service.get_export_data(employee_id, from_date, to_date)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Lịch sử chấm công"

    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="2563EB", end_color="2563EB", fill_type="solid")
    center = Alignment(horizontal="center")

    headers = ["STT", "Mã NV", "Tên nhân viên", "Phòng ban", "Ca làm", "Ngày", "Giờ vào", "Giờ ra", "Trạng thái", "Tổng giờ", "Giải trình", "Duyệt"]
    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center

    total_hours = 0
    abnormal_days = 0
    
    for i, r in enumerate(records, 1):
        ws.cell(row=i+1, column=1, value=i)
        ws.cell(row=i+1, column=2, value=r.get("ma_nhan_vien", ""))
        ws.cell(row=i+1, column=3, value=r.get("ten_nhan_vien", ""))
        ws.cell(row=i+1, column=4, value=r.get("phong_ban", ""))
        
        ca = r.get("ten_ca")
        if ca and r.get("gio_bat_dau") and r.get("gio_ket_thuc"):
            ca = f"{ca} ({r.get('gio_bat_dau')} - {r.get('gio_ket_thuc')})"
        ws.cell(row=i+1, column=5, value=ca or "Chưa xếp ca")
        ws.cell(row=i+1, column=6, value=str(r.get("ngay", "")))
        
        ci = r.get("check_in")
        co = r.get("check_out")
        ws.cell(row=i+1, column=7, value=ci.strftime("%H:%M:%S") if ci else "")
        ws.cell(row=i+1, column=8, value=co.strftime("%H:%M:%S") if co else "")
        
        tt = r.get("trang_thai", "")
        is_abnormal = tt in ["late", "late_early", "early_out"]
        if is_abnormal:
            abnormal_days += 1
            
        status_text = "Bất thường" if is_abnormal else "Đúng giờ" if ci else "Chưa vào"
        ws.cell(row=i+1, column=9, value=status_text)
        
        # Chỉ cộng giờ nếu không bất thường HOẶC bất thường đã được duyệt
        current_hours = float(r.get("tong_gio") or 0)
        if not is_abnormal or r.get("admin_duyet_bat_thuong"):
            total_hours += current_hours
            
        ws.cell(row=i+1, column=10, value=current_hours)
        ws.cell(row=i+1, column=11, value=r.get("giai_trinh", ""))
        ws.cell(row=i+1, column=12, value="Đã duyệt" if r.get("admin_duyet_bat_thuong") else "Chờ duyệt" if is_abnormal else "")

    # Dòng tổng kết
    last_row = len(records) + 2
    ws.cell(row=last_row, column=1, value="TỔNG CỘNG").font = Font(bold=True)
    ws.merge_cells(start_row=last_row, start_column=1, end_row=last_row, end_column=9)
    
    total_hours_cell = ws.cell(row=last_row, column=10, value=round(total_hours, 2))
    total_hours_cell.font = Font(bold=True)
    
    ws.cell(row=last_row+1, column=1, value=f"Tổng số ngày bất thường: {abnormal_days}").font = Font(bold=True)
    ws.cell(row=last_row+2, column=1, value="* Ghi chú: Chỉ tính giờ làm việc cho các ngày đúng giờ hoặc bất thường đã được Admin duyệt.").font = Font(italic=True, size=10)

    for col in ws.columns:
        max_len = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = max_len + 4

    stream = io.BytesIO()
    wb.save(stream)
    stream.seek(0)

    return StreamingResponse(
        stream,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=cham_cong.xlsx"}
    )

@router.post("/{record_id}/explain")
def explain_abnormal(record_id: int, giai_trinh: str):
    if not attendance_service.update_explanation(record_id, giai_trinh):
        raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
    return {"message": "Đã gửi giải trình"}


@router.post("/{record_id}/approve")
def approve_abnormal(record_id: int, approve: bool = True):
    if not attendance_service.update_approval(record_id, approve):
        raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
    return {"message": "Đã cập nhật trạng thái duyệt"}
