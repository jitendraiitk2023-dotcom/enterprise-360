from sqlalchemy.orm import Session

from app.meeting_repository import MeetingRepository
from app.meeting_models import Meeting


def get_all_meetings(db: Session):
    repository = MeetingRepository(db)
    return repository.get_all()


def get_meeting_by_id(db: Session, meeting_id: str):
    repository = MeetingRepository(db)
    return repository.get_by_id(meeting_id)


def create_meeting(db: Session, meeting: Meeting):
    repository = MeetingRepository(db)
    return repository.create(meeting)


def update_meeting(db: Session, meeting_id: str, updates: dict):
    repository = MeetingRepository(db)
    return repository.update(meeting_id, updates)


def delete_meeting(db: Session, meeting_id: str):
    repository = MeetingRepository(db)
    return repository.delete(meeting_id)