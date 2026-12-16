from app.database import SessionLocal, create_tables
from app.db_models import EmployeeDB
from app.repository import SQLAlchemyRepository

# Make sure tables exist
create_tables()

# Open database session
db = SessionLocal()

try:
    employee_repo = SQLAlchemyRepository(
        db=db,
        model=EmployeeDB,
        id_field="employee_id"
    )

    # CREATE
    employee = employee_repo.create({
        "employee_id": "EMP999",
        "full_name": "Test Employee",
        "department": "Testing",
        "designation": "Test Engineer",
        "skills": ["Python", "API Testing"]
    })

    print("Created:", employee.full_name)

    # READ
    employee = employee_repo.get_by_id("EMP999")

    print("Retrieved:", employee.full_name)

    # READ ALL
    employees = employee_repo.get_all(limit=10)

    print("Records returned:", len(employees))

    # UPDATE
    employee = employee_repo.update(
        "EMP999",
        {"designation": "Senior Test Engineer"}
    )

    print("Updated:", employee.designation)

    # DELETE
    deleted = employee_repo.delete("EMP999")

    print("Deleted:", deleted)

    # VERIFY DELETE
    employee = employee_repo.get_by_id("EMP999")

    print("Exists after deletion:", employee is not None)

finally:
    db.close()