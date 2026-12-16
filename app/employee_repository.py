
from sqlalchemy.orm import Session

from app.repository import SQLAlchemyRepository
from app.db_models import EmployeeDB


class EmployeeRepository(SQLAlchemyRepository):

    def __init__(self, db: Session):
        super().__init__(
            db=db,
            model=EmployeeDB,
            id_field="employee_id"
        )
