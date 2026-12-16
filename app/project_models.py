from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


ProjectStatus = Literal[
    "Planning",
    "In Progress",
    "Completed",
    "On Hold"
]


class Project(BaseModel):
    """
    Representation of an Enterprise 360 project.
    """

    project_id: str = Field(
        ...,
        min_length=1,
        description="Unique project identification number"
    )

    project_name: str = Field(
        ...,
        min_length=2,
        description="Name of the project"
    )

    project_manager: str = Field(
        ...,
        min_length=2,
        description="Full name of the project manager"
    )

    status: ProjectStatus = Field(
        default="Planning",
        description="Current project status"
    )

    start_date: date = Field(
        ...,
        description="Project start date"
    )

    end_date: date | None = Field(
        default=None,
        description="Expected project completion date"
    )

    team_members: list[str] = Field(
        default_factory=list,
        description="Employee IDs assigned to the project"
    )