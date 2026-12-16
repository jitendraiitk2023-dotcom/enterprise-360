"""Load sample employees, projects, issues, meetings and messages.

Usage:  python -m scripts.seed_database
Existing records with the same IDs are skipped, so it is safe to run twice.
"""

from app.database import SessionLocal, create_tables
from app.db_models import EmployeeDB, ProjectDB, IssueDB, MeetingDB, MessageDB
from app import sample_data


def _rows():
    for employee in sample_data.get_all_employees():
        yield EmployeeDB, "employee_id", employee.model_dump()
    for project in sample_data.get_all_projects():
        yield ProjectDB, "project_id", project.model_dump()
    for issue in sample_data.get_all_issues():
        yield IssueDB, "issue_id", issue.model_dump()
    for meeting in sample_data.get_all_meetings():
        data = meeting.model_dump()
        # JSON column: store action items with ISO-formatted dates
        data["action_items"] = [a.model_dump(mode="json") for a in meeting.action_items]
        yield MeetingDB, "meeting_id", data
    for message in sample_data.get_all_messages():
        yield MessageDB, "message_id", message.model_dump()


def seed():
    create_tables()
    db = SessionLocal()
    added = skipped = 0
    try:
        for model, id_field, data in _rows():
            if db.get(model, data[id_field]) is not None:
                skipped += 1
                continue
            db.add(model(**data))
            added += 1
        db.commit()
    finally:
        db.close()
    print(f"Seed complete: {added} added, {skipped} already present.")


if __name__ == "__main__":
    seed()
