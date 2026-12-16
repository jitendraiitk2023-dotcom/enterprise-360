
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db_models import (
    EmployeeDB,
    ProjectDB,
    IssueDB,
    MeetingDB,
    MessageDB
)


def get_dashboard_summary(db: Session):

    employees = db.scalars(
        select(EmployeeDB)
    ).all()

    projects = db.scalars(
        select(ProjectDB)
    ).all()

    issues = db.scalars(
        select(IssueDB)
    ).all()

    meetings = db.scalars(
        select(MeetingDB)
    ).all()

    messages = db.scalars(
        select(MessageDB)
    ).all()

    today = date.today()

    # Employee statistics
    employees_by_department = {}

    for employee in employees:
        department = employee.department
        employees_by_department[department] = (
            employees_by_department.get(department, 0) + 1
        )

    # Project statistics
    projects_by_status = {}

    for project in projects:
        projects_by_status[project.status] = (
            projects_by_status.get(project.status, 0) + 1
        )

    active_projects = sum(
        1 for project in projects
        if project.status == "In Progress"
    )

    # Issue statistics
    issues_by_status = {}
    issues_by_priority = {}

    for issue in issues:
        issues_by_status[issue.status] = (
            issues_by_status.get(issue.status, 0) + 1
        )

        issues_by_priority[issue.priority] = (
            issues_by_priority.get(issue.priority, 0) + 1
        )

    overdue_issues = sum(
        1 for issue in issues
        if issue.due_date is not None
        and issue.due_date < today
        and issue.status != "Completed"
    )

    # Meeting statistics
    total_action_items = sum(
        len(meeting.action_items or [])
        for meeting in meetings
    )

    completed_action_items = sum(
        1
        for meeting in meetings
        for action in (meeting.action_items or [])
        if action.get("status") == "Completed"
    )

    return {
        "employees": {
            "total": len(employees),
            "by_department": employees_by_department
        },
        "projects": {
            "total": len(projects),
            "active": active_projects,
            "by_status": projects_by_status
        },
        "issues": {
            "total": len(issues),
            "by_status": issues_by_status,
            "by_priority": issues_by_priority,
            "overdue": overdue_issues
        },
        "meetings": {
            "total": len(meetings),
            "total_action_items": total_action_items,
            "completed_action_items": completed_action_items
        },
        "messages": {
            "total": len(messages)
        }
    }
