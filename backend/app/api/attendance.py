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

    headers = ["STT", "Mã NV", "Tên nhân viên", "Phòng ban", "Ca làm", "Ngày", "Giờ vào", "Trạng thái vào", "Giờ ra", "Trạng thái ra", "Tổng giờ"]
    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center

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
        tt = r.get("trang_thai", "")
        ws.cell(row=i+1, column=8, value="Đi muộn" if tt in ["late", "late_early"] else "Đúng giờ" if ci else "")
        ws.cell(row=i+1, column=9, value=co.strftime("%H:%M:%S") if co else "")
        
        tt_out = ""
        if co:
            tt_out = "Đúng giờ"
            if tt in ["early_out", "late_early"]:
                tt_out = "Về sớm"
            elif r.get("gio_ket_thuc"):
                fmt_ra = "%H:%M:%S" if len(r["gio_ket_thuc"]) > 5 else "%H:%M"
                dt_ra = datetime.strptime(f'{r.get("ngay")} {r["gio_ket_thuc"]}', f'%Y-%m-%d {fmt_ra}')
                if (co.replace(tzinfo=None) - dt_ra).total_seconds() >= 1800:
                    tt_out = "Về muộn"
        
        ws.cell(row=i+1, column=10, value=tt_out)
        ws.cell(row=i+1, column=11, value=float(r.get("tong_gio") or 0))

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
