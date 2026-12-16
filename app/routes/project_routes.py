from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.project_models import Project

from app.service.project_service import (
    get_all_projects,
    get_project_by_id,
    create_project,
    update_project,
    delete_project
)


router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


ProjectSortField = Literal[
    "project_id",
    "project_name",
    "project_manager",
    "status",
    "start_date",
    "end_date"
]


# ==========================================
# GET PROJECTS
# Pagination + search + filter + sort
# ==========================================

@router.get("/")
def list_projects(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    status: str | None = Query(default=None),
    search: str | None = Query(default=None, max_length=100),
    sort_by: ProjectSortField = Query(default="project_id"),
    sort_order: Literal["asc", "desc"] = Query(default="asc"),
    db: Session = Depends(get_db)
):
    return get_all_projects(
        db=db,
        limit=limit,
        offset=offset,
        status=status,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )


# ==========================================
# GET PROJECT BY ID
# ==========================================

@router.get("/{project_id}")
def get_project(
    project_id: str,
    db: Session = Depends(get_db)
):
    project = get_project_by_id(
        db,
        project_id
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return project


# ==========================================
# CREATE PROJECT
# ==========================================

@router.post("/", status_code=201)
def add_project(
    project: Project,
    db: Session = Depends(get_db)
):
    existing = get_project_by_id(
        db,
        project.project_id
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Project already exists"
        )

    created_project = create_project(
        db,
        project
    )

    return created_project


# ==========================================
# UPDATE PROJECT
# ==========================================

@router.put("/{project_id}")
def edit_project(
    project_id: str,
    updates: dict,
    db: Session = Depends(get_db)
):
    project = update_project(
        db,
        project_id,
        updates
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return project


# ==========================================
# DELETE PROJECT
# ==========================================

@router.delete("/{project_id}")
def remove_project(
    project_id: str,
    db: Session = Depends(get_db)
):
    deleted = delete_project(
        db,
        project_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    return {
        "success": True,
        "message": "Project deleted successfully",
        "project_id": project_id
    }