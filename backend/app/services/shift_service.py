from app.repositories import shift_repo


def list_shifts():
    return shift_repo.get_all_shifts()


def create_shift(data: dict) -> dict:
    return shift_repo.create_shift(data)


def assign_shift(employee_id: int, shift_id: int) -> bool:
    return shift_repo.assign_shift(employee_id, shift_id)


def get_employee_shifts(employee_id: int):
    return shift_repo.get_employee_shifts(employee_id)
