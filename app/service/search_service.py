
from sqlalchemy import select, or_
from sqlalchemy.orm import Session

from app.db_models import (
    EmployeeDB,
    ProjectDB,
    IssueDB,
    MeetingDB,
    MessageDB
)


def search_enterprise_data(db: Session, query: str):

    search_term = f"%{query.strip()}%"
    results = []

    # Search employees
    employees = db.scalars(
        select(EmployeeDB).where(
            or_(
                EmployeeDB.full_name.ilike(search_term),
                EmployeeDB.department.ilike(search_term),
                EmployeeDB.designation.ilike(search_term),
                EmployeeDB.employee_id.ilike(search_term)
            )
        )
    ).all()

    for employee in employees:
        results.append({
            "type": "employee",
            "id": employee.employee_id,
            "title": employee.full_name,
            "details": f"{employee.designation} - {employee.department}"
        })

    # Search projects
    projects = db.scalars(
        select(ProjectDB).where(
            or_(
                ProjectDB.project_name.ilike(search_term),
                ProjectDB.project_id.ilike(search_term),
                ProjectDB.project_manager.ilike(search_term),
                ProjectDB.status.ilike(search_term)
            )
        )
    ).all()

    for project in projects:
        results.append({
            "type": "project",
            "id": project.project_id,
            "title": project.project_name,
            "details": f"{project.status} - Manager: {project.project_manager}"
        })

    # Search issues
    issues = db.scalars(
        select(IssueDB).where(
            or_(
                IssueDB.issue_id.ilike(search_term),
                IssueDB.title.ilike(search_term),
                IssueDB.description.ilike(search_term),
                IssueDB.status.ilike(search_term),
                IssueDB.priority.ilike(search_term)
            )
        )
    ).all()

    for issue in issues:
        results.append({
            "type": "issue",
            "id": issue.issue_id,
            "title": issue.title,
            "details": (
                f"Project: {issue.project_id} | "
                f"Status: {issue.status} | "
                f"Priority: {issue.priority}"
            )
        })

    # Search meetings
    meetings = db.scalars(
        select(MeetingDB).where(
            or_(
                MeetingDB.meeting_id.ilike(search_term),
                MeetingDB.title.ilike(search_term),
                MeetingDB.summary.ilike(search_term)
            )
        )
    ).all()

    for meeting in meetings:
        results.append({
            "type": "meeting",
            "id": meeting.meeting_id,
            "title": meeting.title,
            "details": meeting.summary
        })

    # Search messages
    messages = db.scalars(
        select(MessageDB).where(
            or_(
                MessageDB.message_id.ilike(search_term),
                MessageDB.content.ilike(search_term),
                MessageDB.channel.ilike(search_term)
            )
        )
    ).all()

    for message in messages:
        results.append({
            "type": "message",
            "id": message.message_id,
            "title": message.channel,
            "details": message.content
        })

    return results
