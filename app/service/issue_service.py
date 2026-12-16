from sqlalchemy.orm import Session

from app.issue_repository import IssueRepository
from app.issue_models import Issue


ISSUE_SEARCH_FIELDS = [
    "issue_id",
    "title",
    "description",
    "project_id",
    "assigned_to"
]

ISSUE_SORT_FIELDS = [
    "issue_id",
    "project_id",
    "title",
    "assigned_to",
    "status",
    "priority",
    "created_date",
    "due_date"
]


def get_all_issues(
    db: Session,
    limit: int = 20,
    offset: int = 0,
    project_id: str | None = None,
    status: str | None = None,
    priority: str | None = None,
    assigned_to: str | None = None,
    search: str | None = None,
    sort_by: str = "created_date",
    sort_order: str = "desc"
):

    repository = IssueRepository(db)

    filters = {
        "project_id": project_id,
        "status": status,
        "priority": priority,
        "assigned_to": assigned_to
    }

    filters = {
        key: value
        for key, value in filters.items()
        if value is not None
    }

    issues = repository.list_records(
        limit=limit,
        offset=offset,
        filters=filters,
        search=search,
        search_fields=ISSUE_SEARCH_FIELDS,
        sort_by=sort_by,
        sort_order=sort_order,
        allowed_sort_fields=ISSUE_SORT_FIELDS
    )

    total = repository.count_records(
        filters=filters,
        search=search,
        search_fields=ISSUE_SEARCH_FIELDS
    )

    return {
        "success": True,
        "data": issues,
        "pagination": {
            "total": total,
            "count": len(issues),
            "limit": limit,
            "offset": offset,
            "has_more": offset + len(issues) < total
        }
    }


def get_issue_by_id(db: Session, issue_id: str):

    repository = IssueRepository(db)

    return repository.get_by_id(issue_id)


def get_issues_by_project(db: Session, project_id: str):

    repository = IssueRepository(db)

    return repository.list_records(
        limit=100,
        offset=0,
        filters={"project_id": project_id},
        sort_by="created_date",
        sort_order="desc",
        allowed_sort_fields=ISSUE_SORT_FIELDS
    )


def create_issue(db: Session, issue: Issue):

    repository = IssueRepository(db)

    return repository.create(issue)


def update_issue(db: Session, issue_id: str, updates: dict):

    repository = IssueRepository(db)

    return repository.update(issue_id, updates)


def delete_issue(db: Session, issue_id: str):

    repository = IssueRepository(db)

    return repository.delete(issue_id)