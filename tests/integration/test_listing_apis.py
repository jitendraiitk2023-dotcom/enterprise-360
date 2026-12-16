from datetime import date

import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app import db_models

from app.project_repository import ProjectRepository
from app.issue_repository import IssueRepository


# ==========================================
# TEST DATABASE
# ==========================================

@pytest.fixture
def db_session():

    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(bind=test_engine)

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False
    )

    db = TestingSessionLocal()

    # --------------------------------------
    # Insert sample projects
    # --------------------------------------

    db.add_all([
        db_models.ProjectDB(
            project_id="PROJ001",
            project_name="AI Workforce Platform",
            project_manager="Ravi Kumar",
            status="In Progress",
            start_date=date(2026, 1, 1),
            team_members=["EMP001"]
        ),
        db_models.ProjectDB(
            project_id="PROJ002",
            project_name="HR Automation",
            project_manager="Neha Sharma",
            status="Planning",
            start_date=date(2026, 2, 1),
            team_members=["EMP002"]
        ),
        db_models.ProjectDB(
            project_id="PROJ003",
            project_name="Analytics Dashboard",
            project_manager="Ravi Kumar",
            status="Completed",
            start_date=date(2026, 3, 1),
            team_members=["EMP001"]
        )
    ])

    # --------------------------------------
    # Insert sample issues
    # --------------------------------------

    db.add_all([
        db_models.IssueDB(
            issue_id="ISSUE001",
            project_id="PROJ001",
            title="Build AI module",
            description="Develop AI workforce module",
            assigned_to="EMP001",
            status="In Progress",
            priority="High",
            created_date=date(2026, 11, 1),
            due_date=date(2026, 12, 1)
        ),
        db_models.IssueDB(
            issue_id="ISSUE002",
            project_id="PROJ001",
            title="Fix database bug",
            description="Resolve MySQL connection issue",
            assigned_to="EMP002",
            status="Pending",
            priority="Critical",
            created_date=date(2026, 11, 5),
            due_date=date(2026, 11, 30)
        ),
        db_models.IssueDB(
            issue_id="ISSUE003",
            project_id="PROJ002",
            title="Create HR report",
            description="Build HR analytics report",
            assigned_to="EMP001",
            status="Completed",
            priority="Medium",
            created_date=date(2026, 11, 10),
            due_date=None
        )
    ])

    db.commit()

    yield db

    db.close()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


# ==========================================
# PROJECT PAGINATION TEST
# ==========================================

def test_project_pagination(db_session):

    repository = ProjectRepository(db_session)

    page_1 = repository.list_records(
        limit=2,
        offset=0,
        sort_by="project_id",
        sort_order="asc",
        allowed_sort_fields=[
            "project_id",
            "project_name",
            "status"
        ]
    )

    page_2 = repository.list_records(
        limit=2,
        offset=2,
        sort_by="project_id",
        sort_order="asc",
        allowed_sort_fields=[
            "project_id",
            "project_name",
            "status"
        ]
    )

    assert len(page_1) == 2
    assert len(page_2) == 1

    assert page_1[0].project_id == "PROJ001"
    assert page_2[0].project_id == "PROJ003"


# ==========================================
# PROJECT COUNT TEST
# ==========================================

def test_project_total_count(db_session):

    repository = ProjectRepository(db_session)

    total = repository.count_records()

    assert total == 3


# ==========================================
# PROJECT FILTER TEST
# ==========================================

def test_project_status_filter(db_session):

    repository = ProjectRepository(db_session)

    projects = repository.list_records(
        limit=20,
        offset=0,
        filters={
            "status": "Planning"
        },
        sort_by="project_id",
        sort_order="asc",
        allowed_sort_fields=[
            "project_id",
            "project_name",
            "status"
        ]
    )

    assert len(projects) == 1
    assert projects[0].project_id == "PROJ002"


# ==========================================
# PROJECT SEARCH TEST
# ==========================================

def test_project_search(db_session):

    repository = ProjectRepository(db_session)

    projects = repository.list_records(
        limit=20,
        offset=0,
        search="Analytics",
        search_fields=[
            "project_id",
            "project_name",
            "project_manager"
        ],
        sort_by="project_id",
        sort_order="asc",
        allowed_sort_fields=[
            "project_id",
            "project_name",
            "status"
        ]
    )

    assert len(projects) == 1
    assert projects[0].project_id == "PROJ003"


# ==========================================
# ISSUE PRIORITY FILTER TEST
# ==========================================

def test_issue_priority_filter(db_session):

    repository = IssueRepository(db_session)

    issues = repository.list_records(
        limit=20,
        offset=0,
        filters={
            "priority": "Critical"
        },
        sort_by="issue_id",
        sort_order="asc",
        allowed_sort_fields=[
            "issue_id",
            "project_id",
            "title",
            "status",
            "priority",
            "created_date"
        ]
    )

    assert len(issues) == 1
    assert issues[0].issue_id == "ISSUE002"


# ==========================================
# ISSUE PROJECT FILTER TEST
# ==========================================

def test_issue_project_filter(db_session):

    repository = IssueRepository(db_session)

    issues = repository.list_records(
        limit=20,
        offset=0,
        filters={
            "project_id": "PROJ001"
        },
        sort_by="issue_id",
        sort_order="asc",
        allowed_sort_fields=[
            "issue_id",
            "project_id",
            "title",
            "status",
            "priority",
            "created_date"
        ]
    )

    assert len(issues) == 2


# ==========================================
# ISSUE SEARCH TEST
# ==========================================

def test_issue_search(db_session):

    repository = IssueRepository(db_session)

    issues = repository.list_records(
        limit=20,
        offset=0,
        search="database",
        search_fields=[
            "issue_id",
            "title",
            "description",
            "project_id",
            "assigned_to"
        ],
        sort_by="issue_id",
        sort_order="asc",
        allowed_sort_fields=[
            "issue_id",
            "project_id",
            "title",
            "status",
            "priority",
            "created_date"
        ]
    )

    assert len(issues) == 1
    assert issues[0].issue_id == "ISSUE002"


# ==========================================
# ISSUE COUNT WITH FILTER TEST
# ==========================================

def test_issue_count_with_filter(db_session):

    repository = IssueRepository(db_session)

    total = repository.count_records(
        filters={
            "project_id": "PROJ001"
        }
    )

    assert total == 2


# ==========================================
# SORTING TEST
# ==========================================

def test_issue_sorting_descending(db_session):

    repository = IssueRepository(db_session)

    issues = repository.list_records(
        limit=20,
        offset=0,
        sort_by="created_date",
        sort_order="desc",
        allowed_sort_fields=[
            "issue_id",
            "project_id",
            "title",
            "status",
            "priority",
            "created_date"
        ]
    )

    assert issues[0].issue_id == "ISSUE003"
    assert issues[-1].issue_id == "ISSUE001"


# ==========================================
# INVALID SORT TEST
# ==========================================

def test_invalid_sort_field(db_session):

    repository = ProjectRepository(db_session)

    with pytest.raises(ValueError):

        repository.list_records(
            limit=20,
            offset=0,
            sort_by="password",
            sort_order="asc",
            allowed_sort_fields=[
                "project_id",
                "project_name",
                "status"
            ]
        )