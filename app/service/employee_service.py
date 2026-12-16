from sqlalchemy.orm import Session

from app.employee_repository import EmployeeRepository
from app.model import Employee


def get_all_employees(
    db: Session,
    limit: int = 20,
    offset: int = 0
):
    """Retrieve employees with pagination."""

    repository = EmployeeRepository(db)

    return repository.get_all(
        limit=limit,
        offset=offset
    )


def get_employee_by_id(
    db: Session,
    employee_id: str
):
    """Retrieve a single employee."""

    repository = EmployeeRepository(db)

    return repository.get_by_id(employee_id)


def create_employee(
    db: Session,
    employee: Employee
):
    """Create a new employee."""

    repository = EmployeeRepository(db)

    return repository.create(employee)


def update_employee(
    db: Session,
    employee_id: str,
    updates: dict
):
    """Update an existing employee."""

    repository = EmployeeRepository(db)

    return repository.update(
        employee_id,
        updates
    )


def delete_employee(
    db: Session,
    employee_id: str
):
    """Delete an employee."""

    repository = EmployeeRepository(db)

    return repository.delete(employee_id)