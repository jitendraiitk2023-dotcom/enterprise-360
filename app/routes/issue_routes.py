from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.issue_models import Issue
from app.validators.business_validators import (
    validate_issue_assignment,
    validate_project_exists
)

from app.service.issue_service import (
    get_all_issues,
    get_issue_by_id,
    get_issues_by_project,
    create_issue,
    update_issue,
    delete_issue
)


router = APIRouter(
    prefix="/issues",
    tags=["Issues"]
)


IssueSortField = Literal[
    "issue_id",
    "project_id",
    "title",
    "assigned_to",
    "status",
    "priority",
    "created_date",
    "due_date"
]


# ==========================================
# GET ISSUES
# Pagination + search + filter + sort
# ==========================================

@router.get("/")
def list_issues(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    project_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
    priority: str | None = Query(default=None),
    assigned_to: str | None = Query(default=None),
    search: str | None = Query(default=None, max_length=100),
    sort_by: IssueSortField = Query(default="created_date"),
    sort_order: Literal["asc", "desc"] = Query(default="desc"),
    db: Session = Depends(get_db)
):
    return get_all_issues(
        db=db,
        limit=limit,
        offset=offset,
        project_id=project_id,
        status=status,
        priority=priority,
        assigned_to=assigned_to,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )


# ==========================================
# GET ISSUES BY PROJECT
# ==========================================

@router.get("/project/{project_id}")
def list_project_issues(
    project_id: str,
    db: Session = Depends(get_db)
):
    return get_issues_by_project(
        db,
        project_id
    )


# ==========================================
# GET ISSUE BY ID
# ==========================================

@router.get("/{issue_id}")
def get_issue(
    issue_id: str,
    db: Session = Depends(get_db)
):
    issue = get_issue_by_id(
        db,
        issue_id
    )

    if issue is None:
        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    return issue


# ==========================================
# CREATE ISSUE
# ==========================================

@router.post("/", status_code=201)
def add_issue(
    issue: Issue,
    db: Session = Depends(get_db)
):
    existing = get_issue_by_id(
        db,
        issue.issue_id
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Issue already exists"
        )

    # Referential checks: the project and the assignee must exist
    validate_project_exists(db, issue.project_id)
    validate_issue_assignment(db, issue.assigned_to)

    created_issue = create_issue(
        db,
        issue
    )

    return created_issue


# ==========================================
# UPDATE ISSUE
# ==========================================

@router.put("/{issue_id}")
def edit_issue(
    issue_id: str,
    updates: dict,
    db: Session = Depends(get_db)
):
    issue = update_issue(
        db,
        issue_id,
        updates
    )

    if issue is None:
        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    return issue


# ==========================================
# DELETE ISSUE
# ==========================================

@router.delete("/{issue_id}")
def remove_issue(
    issue_id: str,
    db: Session = Depends(get_db)
):
    deleted = delete_issue(
        db,
        issue_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Issue not found"
        )

    return {
        "success": True,
        "message": "Issue deleted successfully",
        "issue_id": issue_id
    }