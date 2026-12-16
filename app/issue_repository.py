from sqlalchemy.orm import Session

from app.repository import SQLAlchemyRepository
from app.db_models import IssueDB


class IssueRepository(SQLAlchemyRepository):

    def __init__(self, db: Session):
        super().__init__(
            db=db,
            model=IssueDB,
            id_field="issue_id"
        )