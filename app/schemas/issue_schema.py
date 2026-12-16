from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


IssueStatus = Literal[
    "Pending",
    "In Progress",
    "Blocked",
    "Completed"
]

IssuePriority = Literal[
    "Low",
    "Medium",
    "High",
    "Critical"
]


class IssueCreate(BaseModel):
    """Schema used when creating an issue."""

    issue_id: str = Field(
        ...,
        min_length=1,
        max_length=50
    )

    project_id: str = Field(
        ...,
        min_length=1,
        max_length=50
    )

    title: str = Field(
        ...,
        min_length=3,
        max_length=200
    )

    description: str = Field(
        default=""
    )

    assigned_to: str | None = None

    status: IssueStatus = "Pending"

    priority: IssuePriority = "Medium"

    created_date: date

    due_date: date | None = None


class IssueUpdate(BaseModel):
    """Schema used when updating an issue."""

    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=200
    )

    description: str | None = None

    assigned_to: str | None = None

    status: IssueStatus | None = None

    priority: IssuePriority | None = None

    due_date: date | None = None