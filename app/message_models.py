
from datetime import datetime

from pydantic import BaseModel, Field


class Message(BaseModel):
    """
    Represents a workplace communication message.
    """

    message_id: str = Field(
        ...,
        min_length=1,
        description="Unique message identification number"
    )

    sender_id: str = Field(
        ...,
        min_length=1,
        description="Employee ID of the message sender"
    )

    content: str = Field(
        ...,
        min_length=1,
        description="Actual message content"
    )

    channel: str = Field(
        ...,
        min_length=1,
        description="Channel or conversation name"
    )

    project_id: str | None = Field(
        default=None,
        description="Related project ID, if applicable"
    )

    timestamp: datetime = Field(
        ...,
        description="Date and time when the message was sent"
    )
