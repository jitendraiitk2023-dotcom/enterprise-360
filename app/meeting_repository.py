from sqlalchemy.orm import Session

from app.repository import SQLAlchemyRepository
from app.db_models import MeetingDB


class MeetingRepository(SQLAlchemyRepository):

    def __init__(self, db: Session):
        super().__init__(
            db=db,
            model=MeetingDB,
            id_field="meeting_id"
        )