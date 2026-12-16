"""Sample records used to seed a development database (see scripts/seed_database.py)."""

from app.model import Employee
from app.project_models import Project
from app.issue_models import Issue
from app.meeting_models import Meeting, MeetingAction
from app.message_models import Message


# --------------------------------------------------
# 1. EMPLOYEE DATA
# --------------------------------------------------

EMPLOYEES = {
    "EMP001": Employee(
        employee_id="EMP001",
        full_name="Rahul Sharma",
        department="Engineering",
        designation="AI Engineer",
        skills=["Python", "Machine Learning", "FastAPI"]
    ),
    "EMP002": Employee(
        employee_id="EMP002",
        full_name="Priya Singh",
        department="Engineering",
        designation="Software Developer",
        skills=["Python", "React", "SQL"]
    ),
    "EMP003": Employee(
        employee_id="EMP003",
        full_name="Amit Kumar",
        department="Quality Assurance",
        designation="QA Engineer",
        skills=["Testing", "Selenium", "API Testing"]
    )
}


# --------------------------------------------------
# 2. PROJECT DATA
# --------------------------------------------------

PROJECTS = {
    "PROJ001": Project(
        project_id="PROJ001",
        project_name="Enterprise Automation",
        project_manager="Rahul Sharma",
        status="In Progress",
        start_date="2026-11-01",
        end_date="2027-03-31",
        team_members=["EMP001", "EMP002", "EMP003"]
    )
}


# --------------------------------------------------
# 3. ISSUE DATA
# --------------------------------------------------

ISSUES = {
    "TASK001": Issue(
        issue_id="TASK001",
        project_id="PROJ001",
        title="Develop employee API",
        description="Create APIs for employee management.",
        assigned_to="EMP001",
        status="In Progress",
        priority="High",
        created_date="2026-11-14",
        due_date="2026-12-01"
    ),
    "TASK002": Issue(
        issue_id="TASK002",
        project_id="PROJ001",
        title="Develop frontend dashboard",
        description="Create the employee dashboard interface.",
        assigned_to="EMP002",
        status="Pending",
        priority="Medium",
        created_date="2026-11-15",
        due_date="2026-12-10"
    ),
    "TASK003": Issue(
        issue_id="TASK003",
        project_id="PROJ001",
        title="Test employee API",
        description="Perform API testing and validation.",
        assigned_to="EMP003",
        status="Pending",
        priority="High",
        created_date="2026-11-16",
        due_date="2026-12-05"
    )
}


# --------------------------------------------------
# 4. MEETING DATA
# --------------------------------------------------

MEETINGS = {
    "MEET001": Meeting(
        meeting_id="MEET001",
        title="Enterprise 360 Project Review",
        meeting_date="2026-11-17",
        participants=["EMP001", "EMP002", "EMP003"],
        summary="Discussion about project progress and pending tasks.",
        action_items=[
            MeetingAction(
                action_id="ACT001",
                description="Complete employee API development.",
                assigned_to="EMP001",
                status="In Progress",
                due_date="2026-12-01"
            ),
            MeetingAction(
                action_id="ACT002",
                description="Prepare dashboard design.",
                assigned_to="EMP002",
                status="Pending",
                due_date="2026-12-10"
            )
        ]
    )
}


# --------------------------------------------------
# 5. MESSAGE DATA
# --------------------------------------------------

MESSAGES = {
    "MSG001": Message(
        message_id="MSG001",
        sender_id="EMP001",
        content="Employee API development is in progress.",
        channel="enterprise-project",
        project_id="PROJ001",
        timestamp="2026-11-17T10:30:00"
    ),
    "MSG002": Message(
        message_id="MSG002",
        sender_id="EMP002",
        content="Dashboard development will start today.",
        channel="enterprise-project",
        project_id="PROJ001",
        timestamp="2026-11-17T11:00:00"
    )
}


# --------------------------------------------------
# 6. DATA RETRIEVAL FUNCTIONS
# --------------------------------------------------

def get_all_employees():
    return list(EMPLOYEES.values())


def get_employee_by_id(employee_id: str):
    return EMPLOYEES.get(employee_id)


def get_all_projects():
    return list(PROJECTS.values())


def get_project_by_id(project_id: str):
    return PROJECTS.get(project_id)


def get_all_issues():
    return list(ISSUES.values())


def get_issue_by_id(issue_id: str):
    return ISSUES.get(issue_id)


def get_issues_by_project(project_id: str):
    return [
        issue for issue in ISSUES.values()
        if issue.project_id == project_id
    ]


def get_all_meetings():
    return list(MEETINGS.values())


def get_meeting_by_id(meeting_id: str):
    return MEETINGS.get(meeting_id)


def get_all_messages():
    return list(MESSAGES.values())


def get_messages_by_project(project_id: str):
    return [
        message for message in MESSAGES.values()
        if message.project_id == project_id
    ]

def get_employee_by_name(full_name: str):
    return next(
        (employee for employee in EMPLOYEES.values()
         if employee.full_name == full_name),
        None
    )
