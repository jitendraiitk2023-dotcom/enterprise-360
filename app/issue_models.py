
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class Issue(BaseModel):
    """
    Represents a task, bug, or development activity.
    """

    issue_id: str = Field(
        ...,
        min_length=1,
        description="Unique issue identification number"
    )

    project_id: str = Field(
        ...,
        min_length=1,
        description="ID of the project associated with this issue"
    )

    title: str = Field(
        ...,
        min_length=3,
        description="Short title of the issue"
    )

    description: str = Field(
        default="",
        description="Detailed explanation of the issue"
    )

    assigned_to: str | None = Field(
        default=None,
        description="Employee ID assigned to this issue"
    )

    status: Literal[
        "Pending",
        "In Progress",
        "Blocked",
        "Completed"
    ] = Field(
        default="Pending",
        description="Current issue status"
    )

    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"

    ] = Field(
        default="Medium",
        description="Priority level of the issue"
    )

    created_date: date = Field(
        ...,
        description="Date when the issue was created"
    )

    due_date: date | None = Field(
        default=None,
        description="Expected issue completion date"
    )
