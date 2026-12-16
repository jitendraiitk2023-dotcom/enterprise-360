from sqlalchemy.orm import Session

from app.project_repository import ProjectRepository
from app.project_models import Project


PROJECT_SEARCH_FIELDS = [
    "project_id",
    "project_name",
    "project_manager"
]

PROJECT_SORT_FIELDS = [
    "project_id",
    "project_name",
    "project_manager",
    "status",
    "start_date",
    "end_date"
]


def get_all_projects(
    db: Session,
    limit: int = 20,
    offset: int = 0,
    status: str | None = None,
    search: str | None = None,
    sort_by: str = "project_id",
    sort_order: str = "asc"
):

    repository = ProjectRepository(db)

    filters = {
        "status": status
    }

    # Remove empty filters
    filters = {
        key: value
        for key, value in filters.items()
        if value is not None
    }

    projects = repository.list_records(
        limit=limit,
        offset=offset,
        filters=filters,
        search=search,
        search_fields=PROJECT_SEARCH_FIELDS,
        sort_by=sort_by,
        sort_order=sort_order,
        allowed_sort_fields=PROJECT_SORT_FIELDS
    )

    total = repository.count_records(
        filters=filters,
        search=search,
        search_fields=PROJECT_SEARCH_FIELDS
    )

    return {
        "success": True,
        "data": projects,
        "pagination": {
            "total": total,
            "count": len(projects),
            "limit": limit,
            "offset": offset,
            "has_more": offset + len(projects) < total
        }
    }


def get_project_by_id(db: Session, project_id: str):

    repository = ProjectRepository(db)

    return repository.get_by_id(project_id)


def create_project(db: Session, project: Project):

    repository = ProjectRepository(db)

    return repository.create(project)


def update_project(db: Session, project_id: str, updates: dict):

    repository = ProjectRepository(db)

    return repository.update(project_id, updates)


def delete_project(db: Session, project_id: str):

    repository = ProjectRepository(db)

    return repository.delete(project_id)