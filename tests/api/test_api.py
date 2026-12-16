"""End-to-end API tests: real FastAPI routes against an isolated in-memory SQLite database."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.app import app
from app.database import Base, get_db
from app import db_models  # noqa: F401  (registers the tables)


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


EMPLOYEE = {
    "employee_id": "EMP101",
    "full_name": "Ravi Kumar",
    "department": "AI",
    "designation": "AI Engineer",
    "skills": ["Python", "LangGraph"],
}


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_employee_crud_lifecycle(client):
    assert client.post("/employees/", json=EMPLOYEE).status_code == 201
    assert client.post("/employees/", json=EMPLOYEE).status_code == 409

    fetched = client.get("/employees/EMP101")
    assert fetched.status_code == 200
    assert fetched.json()["full_name"] == "Ravi Kumar"

    updated = client.put("/employees/EMP101", json={"department": "Platform"})
    assert updated.status_code == 200
    assert updated.json()["department"] == "Platform"

    assert client.delete("/employees/EMP101").status_code == 200
    assert client.get("/employees/EMP101").status_code == 404


def test_employee_validation_error_uses_standard_error_format(client):
    response = client.post("/employees/", json={**EMPLOYEE, "full_name": "A"})
    assert response.status_code == 422
    body = response.json()
    assert body["success"] is False
    assert body["message"] == "Request validation failed"


def test_issue_listing_filters_sorts_and_paginates(client):
    client.post("/projects/", json={
        "project_id": "PROJ1", "project_name": "AI Workforce Platform",
        "project_manager": "Ravi Kumar", "status": "In Progress",
        "start_date": "2026-01-01", "team_members": ["EMP101"],
    })
    for i, priority in enumerate(["High", "Low", "High"], start=1):
        response = client.post("/issues/", json={
            "issue_id": f"ISSUE{i}", "project_id": "PROJ1",
            "title": f"Build feature {i}", "priority": priority,
            "created_date": f"2026-11-0{i}",
        })
        assert response.status_code == 201

    page = client.get("/issues/", params={"priority": "High", "limit": 1}).json()
    assert page["pagination"]["total"] == 2
    assert page["pagination"]["count"] == 1
    assert page["pagination"]["has_more"] is True
    # default sort: newest created_date first
    assert page["data"][0]["issue_id"] == "ISSUE3"


def test_dashboard_and_search(client):
    client.post("/employees/", json=EMPLOYEE)

    summary = client.get("/dashboard/summary").json()
    assert summary["success"] is True
    assert summary["data"]["employees"]["total"] == 1
    assert summary["data"]["employees"]["by_department"] == {"AI": 1}

    results = client.get("/search/", params={"q": "ravi"}).json()["data"]
    assert results["total_results"] == 1
    assert results["results"][0]["type"] == "employee"


def test_unknown_record_returns_standard_404(client):
    response = client.get("/projects/NOPE")
    assert response.status_code == 404
    assert response.json() == {
        **response.json(),
        "success": False,
        "message": "Project not found",
    }


def test_meeting_with_dated_action_items_is_stored(client):
    meeting = {
        "meeting_id": "MEET1", "title": "Sprint review", "meeting_date": "2026-11-17",
        "participants": ["EMP101"], "summary": "Progress review",
        "action_items": [{
            "action_id": "ACT1", "description": "Ship the search API",
            "assigned_to": "EMP101", "status": "Completed", "due_date": "2026-12-01",
        }],
    }
    assert client.post("/meetings/", json=meeting).status_code in (200, 201)

    stored = client.get("/meetings/MEET1").json()
    assert stored["action_items"][0]["due_date"] == "2026-12-01"

    meetings = client.get("/dashboard/summary").json()["data"]["meetings"]
    assert meetings == {"total": 1, "total_action_items": 1, "completed_action_items": 1}


def test_issue_requires_existing_project_and_assignee(client):
    issue = {"issue_id": "ISSUE9", "project_id": "MISSING", "title": "Orphan issue",
             "created_date": "2026-11-01"}
    response = client.post("/issues/", json=issue)
    assert response.status_code == 404
    assert response.json()["message"] == "Project 'MISSING' not found"

    client.post("/projects/", json={
        "project_id": "PROJ9", "project_name": "Search", "project_manager": "Ravi Kumar",
        "start_date": "2026-01-01",
    })
    response = client.post("/issues/", json={**issue, "project_id": "PROJ9", "assigned_to": "EMP404"})
    assert response.status_code == 404
    assert response.json()["message"] == "Employee 'EMP404' not found"
