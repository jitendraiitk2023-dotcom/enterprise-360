from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.db_models import EmployeeDB
from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate
)
from app.schemas.issue_schema import (
    IssueCreate,
    IssueUpdate
)
from app.validators.business_validators import (
    validate_employee_exists,
    validate_project_exists,
    validate_project_manager,
    validate_issue_assignment
)


# ==========================================
# EMPLOYEE SCHEMA TESTS
# ==========================================

def test_valid_employee_creation():
    employee = EmployeeCreate(
        employee_id="EMP701",
        full_name="Ravi Kumar",
        department="AI",
        designation="AI Engineer",
        skills=["Python", "Machine Learning"]
    )

    assert employee.employee_id == "EMP701"
    assert employee.full_name == "Ravi Kumar"
    assert employee.department == "AI"
    assert len(employee.skills) == 2


def test_invalid_employee_name():
    with pytest.raises(ValueError):
        EmployeeCreate(
            employee_id="EMP702",
            full_name="A",
            department="AI",
            designation="Engineer"
        )


def test_employee_update_partial_data():
    update = EmployeeUpdate(
        department="Data Science"
    )

    data = update.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    assert data == {
        "department": "Data Science"
    }


# ==========================================
# ISSUE SCHEMA TESTS
# ==========================================

def test_valid_issue_creation():
    issue = IssueCreate(
        issue_id="ISSUE701",
        project_id="PROJ101",
        title="Build analytics module",
        description="Develop employee analytics",
        assigned_to="EMP701",
        status="Pending",
        priority="High",
        created_date="2026-11-23"
    )

    assert issue.issue_id == "ISSUE701"
    assert issue.priority == "High"


def test_invalid_issue_priority():
    with pytest.raises(ValueError):
        IssueCreate(
            issue_id="ISSUE702",
            project_id="PROJ101",
            title="Build analytics module",
            description="Develop employee analytics",
            status="Pending",
            priority="Urgent",
            created_date="2026-11-23"
        )


def test_issue_update_partial_data():
    update = IssueUpdate(
        status="In Progress"
    )

    data = update.model_dump(
        exclude_unset=True
    )

    assert data == {
        "status": "In Progress"
    }


# ==========================================
# EMPLOYEE BUSINESS VALIDATION TESTS
# ==========================================

def test_employee_validation_success():
    db = MagicMock()

    employee = MagicMock()
    employee.employee_id = "EMP701"

    db.get.return_value = employee

    result = validate_employee_exists(
        db,
        "EMP701"
    )

    assert result.employee_id == "EMP701"


def test_employee_validation_failure():
    db = MagicMock()
    db.get.return_value = None

    with pytest.raises(HTTPException) as exc:
        validate_employee_exists(
            db,
            "EMP999"
        )

    assert exc.value.status_code == 404


# ==========================================
# PROJECT BUSINESS VALIDATION TESTS
# ==========================================

def test_project_validation_failure():
    db = MagicMock()
    db.get.return_value = None

    with pytest.raises(HTTPException) as exc:
        validate_project_exists(
            db,
            "PROJ999"
        )

    assert exc.value.status_code == 404


def test_project_manager_validation_success():
    db = MagicMock()

    employee = MagicMock()
    employee.full_name = "Ravi Kumar"

    db.scalar.return_value = employee

    result = validate_project_manager(
        db,
        "Ravi Kumar"
    )

    assert result.full_name == "Ravi Kumar"


def test_project_manager_validation_failure():
    db = MagicMock()
    db.scalar.return_value = None

    with pytest.raises(HTTPException) as exc:
        validate_project_manager(
            db,
            "Unknown Manager"
        )

    assert exc.value.status_code == 404


# ==========================================
# ISSUE ASSIGNMENT TESTS
# ==========================================

def test_issue_assignment_success():
    db = MagicMock()

    employee = MagicMock()
    employee.employee_id = "EMP701"

    db.get.return_value = employee

    result = validate_issue_assignment(
        db,
        "EMP701"
    )

    assert result.employee_id == "EMP701"


def test_issue_assignment_optional():
    db = MagicMock()

    result = validate_issue_assignment(
        db,
        None
    )

    assert result is None
    db.get.assert_not_called()