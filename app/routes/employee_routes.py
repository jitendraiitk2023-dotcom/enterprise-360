from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query
)
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from app.service.employee_service import (
    get_all_employees,
    get_employee_by_id,
    create_employee,
    update_employee,
    delete_employee
)


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# ==========================================
# GET ALL EMPLOYEES - PAGINATION
# ==========================================

@router.get("/")
def list_employees(
    limit: int = Query(
        default=20,
        ge=1,
        le=100
    ),
    offset: int = Query(
        default=0,
        ge=0
    ),
    db: Session = Depends(get_db)
):
    employees = get_all_employees(
        db,
        limit=limit,
        offset=offset
    )

    return {
        "success": True,
        "limit": limit,
        "offset": offset,
        "count": len(employees),
        "data": employees
    }


# ==========================================
# GET EMPLOYEE BY ID
# ==========================================

@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(
    employee_id: str,
    db: Session = Depends(get_db)
):
    employee = get_employee_by_id(
        db,
        employee_id
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# ==========================================
# CREATE EMPLOYEE
# ==========================================

@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=201
)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    existing = get_employee_by_id(
        db,
        employee.employee_id
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Employee already exists"
        )

    created_employee = create_employee(
        db,
        employee
    )

    return created_employee


# ==========================================
# UPDATE EMPLOYEE
# ==========================================

@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def edit_employee(
    employee_id: str,
    updates: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    update_data = updates.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No valid update fields provided"
        )

    employee = update_employee(
        db,
        employee_id,
        update_data
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# ==========================================
# DELETE EMPLOYEE
# ==========================================

@router.delete("/{employee_id}")
def remove_employee(
    employee_id: str,
    db: Session = Depends(get_db)
):
    deleted = delete_employee(
        db,
        employee_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "success": True,
        "message": "Employee deleted successfully",
        "employee_id": employee_id
    }