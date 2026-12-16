from sqlalchemy.orm import Session

from app.message_repository import MessageRepository
from app.message_models import Message


def get_all_messages(db: Session):
    repository = MessageRepository(db)
    return repository.get_all()


def get_message_by_id(db: Session, message_id: str):
    repository = MessageRepository(db)
    return repository.get_by_id(message_id)


def create_message(db: Session, message: Message):
    repository = MessageRepository(db)
    return repository.create(message)


def update_message(db: Session, message_id: str, updates: dict):
    repository = MessageRepository(db)
    return repository.update(message_id, updates)


def delete_message(db: Session, message_id: str):
    repository = MessageRepository(db)
    return repository.delete(message_id)