from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.message_models import Message

from app.service.message_service import (
    get_all_messages,
    get_message_by_id,
    create_message,
    update_message,
    delete_message
)

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)


@router.get("/")
def list_messages(db: Session = Depends(get_db)):
    return get_all_messages(db)


@router.get("/{message_id}")
def get_message(message_id: str, db: Session = Depends(get_db)):
    message = get_message_by_id(db, message_id)

    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")

    return message


@router.post("/")
def add_message(message: Message, db: Session = Depends(get_db)):
    existing = get_message_by_id(db, message.message_id)

    if existing:
        raise HTTPException(status_code=409, detail="Message already exists")

    return create_message(db, message)


@router.put("/{message_id}")
def edit_message(
    message_id: str,
    updates: dict,
    db: Session = Depends(get_db)
):
    message = update_message(db, message_id, updates)

    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")

    return message


@router.delete("/{message_id}")
def remove_message(message_id: str, db: Session = Depends(get_db)):
    deleted = delete_message(db, message_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Message not found")

    return {"message": "Message deleted successfully"}