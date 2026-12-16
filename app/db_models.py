from datetime import date, datetime

from sqlalchemy import (
    String,
    Text,
    Date,
    DateTime,
    Float,
    JSON
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


# ==================================================
# EMPLOYEE TABLE
# ==================================================

class EmployeeDB(Base):

    __tablename__ = "employees"

    employee_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    department: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    designation: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    skills: Mapped[list] = mapped_column(
        JSON,
        default=list
    )


# ==================================================
# PROJECT TABLE
# ==================================================

class ProjectDB(Base):

    __tablename__ = "projects"

    project_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    project_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    project_manager: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="Planning"
    )

    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    end_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    team_members: Mapped[list] = mapped_column(
        JSON,
        default=list
    )


# ==================================================
# ISSUE TABLE
# ==================================================

class IssueDB(Base):

    __tablename__ = "issues"

    issue_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    project_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        default=""
    )

    assigned_to: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
        index=True
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="Pending"
    )

    priority: Mapped[str] = mapped_column(
        String(50),
        default="Medium"
    )

    created_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    due_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )


# ==================================================
# MEETING TABLE
# ==================================================

class MeetingDB(Base):

    __tablename__ = "meetings"

    meeting_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    meeting_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    participants: Mapped[list] = mapped_column(
        JSON,
        default=list
    )

    summary: Mapped[str] = mapped_column(
        Text,
        default=""
    )

    action_items: Mapped[list] = mapped_column(
        JSON,
        default=list
    )


# ==================================================
# MESSAGE TABLE
# ==================================================

class MessageDB(Base):

    __tablename__ = "messages"

    message_id: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    sender_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        index=True
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    channel: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    project_id: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
        index=True
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )