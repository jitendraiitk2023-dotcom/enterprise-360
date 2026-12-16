from sqlalchemy.orm import Session

from app.repository import SQLAlchemyRepository
from app.db_models import ProjectDB


class ProjectRepository(SQLAlchemyRepository):

    def __init__(self, db: Session):
        super().__init__(
            db=db,
            model=ProjectDB,
            id_field="project_id"
        )