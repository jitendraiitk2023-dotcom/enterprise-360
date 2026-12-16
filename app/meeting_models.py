
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class MeetingAction(BaseModel):
    """
    Represents an action item assigned during a meeting.
    """

    action_id: str = Field(
        ...,
        min_length=1,
        description="Unique action item identification number"
    )

    description: str = Field(
        ...,
        min_length=3,
        description="Description of the action item"
    )

    assigned_to: str | None = Field(
        default=None,
        description="Employee ID responsible for this action"
    )

    status: Literal[
        "Pending",
        "In Progress",
        "Completed"
    ] = Field(
        default="Pending",
        description="Current action item status"
    )

    due_date: date | None = Field(
        default=None,
        description="Expected completion date"
    )


class Meeting(BaseModel):
    """
    Represents a company meeting in Enterprise 360.
    """

    meeting_id: str = Field(
        ...,
        min_length=1,
        description="Unique meeting identification number"
    )

    title: str = Field(
        ...,
        min_length=3,
        description="Title of the meeting"
    )

    meeting_date: date = Field(
        ...,
        description="Date on which the meeting was conducted"
    )

    participants: list[str] = Field(
        default_factory=list,
        description="Employee IDs of meeting participants"
    )

    summary: str = Field(
        default="",
        description="Summary of the meeting discussion"
    )

    action_items: list[MeetingAction] = Field(
        default_factory=list,
        description="Tasks assigned during the meeting"
    )
