
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.db_models import EmployeeDB, ProjectDB
# ==========================================
# EMPLOYEE VALIDATION
# ==========================================

def validate_employee_exists(
    db: Session,
    employee_id: str
) -> EmployeeDB:

    employee = db.get(
        EmployeeDB,
        employee_id
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail=f"Employee '{employee_id}' not found"
        )

    return employee


# ==========================================
# PROJECT VALIDATION
# ==========================================

def validate_project_exists(
    db: Session,
    project_id: str
) -> ProjectDB:

    project = db.get(
        ProjectDB,
        project_id
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail=f"Project '{project_id}' not found"
        )

    return project


# ==========================================
# PROJECT MANAGER VALIDATION
# ==========================================

def validate_project_manager(
    db: Session,
    manager_name: str
) -> EmployeeDB:

    statement = select(EmployeeDB).where(
        EmployeeDB.full_name == manager_name
    )

    employee = db.scalar(statement)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail=f"Project manager '{manager_name}' not found"
        )

    return employee


# ==========================================
# ISSUE ASSIGNMENT VALIDATION
# ==========================================

def validate_issue_assignment(
    db: Session,
    employee_id: str | None
) -> EmployeeDB | None:

    if employee_id is None:
        return None

    return validate_employee_exists(
        db,
        employee_id
    )

