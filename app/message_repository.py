from sqlalchemy.orm import Session

from app.repository import SQLAlchemyRepository
from app.db_models import MessageDB


class MessageRepository(SQLAlchemyRepository):

    def __init__(self, db: Session):
        super().__init__(
            db=db,
            model=MessageDB,
            id_field="message_id"
        )