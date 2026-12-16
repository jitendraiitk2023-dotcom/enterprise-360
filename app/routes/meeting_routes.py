from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.meeting_models import Meeting

from app.service.meeting_service import (
    get_all_meetings,
    get_meeting_by_id,
    create_meeting,
    update_meeting,
    delete_meeting
)

router = APIRouter(
    prefix="/meetings",
    tags=["Meetings"]
)


@router.get("/")
def list_meetings(db: Session = Depends(get_db)):
    return get_all_meetings(db)


@router.get("/{meeting_id}")
def get_meeting(meeting_id: str, db: Session = Depends(get_db)):
    meeting = get_meeting_by_id(db, meeting_id)

    if meeting is None:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return meeting


@router.post("/")
def add_meeting(meeting: Meeting, db: Session = Depends(get_db)):
    existing = get_meeting_by_id(db, meeting.meeting_id)

    if existing:
        raise HTTPException(status_code=409, detail="Meeting already exists")

    return create_meeting(db, meeting)


@router.put("/{meeting_id}")
def edit_meeting(
    meeting_id: str,
    updates: dict,
    db: Session = Depends(get_db)
):
    meeting = update_meeting(db, meeting_id, updates)

    if meeting is None:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return meeting


@router.delete("/{meeting_id}")
def remove_meeting(meeting_id: str, db: Session = Depends(get_db)):
    deleted = delete_meeting(db, meeting_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return {"message": "Meeting deleted successfully"}