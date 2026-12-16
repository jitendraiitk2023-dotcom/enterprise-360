from typing import Any

from fastapi.encoders import jsonable_encoder
from sqlalchemy import JSON, select, func, or_, inspect as sa_inspect
from sqlalchemy.orm import Session

from pydantic import BaseModel

from app.database import Base


class SQLAlchemyRepository:
    """
    Generic repository for SQLAlchemy CRUD operations,
    pagination, filtering, searching and sorting.
    """

    def __init__(
        self,
        db: Session,
        model: type[Base],
        id_field: str
    ):
        self.db = db
        self.model = model
        self.id_field = id_field

    # ==========================================
    # JSON COLUMN SAFETY
    # ==========================================

    def _json_safe(self, data: dict) -> dict:
        """Convert values stored in JSON columns (e.g. nested dates) to JSON-compatible types."""

        json_columns = {
            column.key
            for column in sa_inspect(self.model).columns
            if isinstance(column.type, JSON)
        }

        return {
            key: jsonable_encoder(value) if key in json_columns else value
            for key, value in data.items()
        }

    # ==========================================
    # GET RECORD BY ID
    # ==========================================

    def get_by_id(self, record_id: Any):

        statement = select(self.model).where(
            getattr(self.model, self.id_field) == record_id
        )

        return self.db.scalar(statement)

    # ==========================================
    # GET ALL RECORDS (BASIC PAGINATION)
    # ==========================================

    def get_all(
        self,
        limit: int = 100,
        offset: int = 0
    ):

        statement = (
            select(self.model)
            .limit(limit)
            .offset(offset)
        )

        return list(
            self.db.scalars(statement).all()
        )

    # ==========================================
    # COUNT ALL RECORDS
    # ==========================================

    def count_all(self):

        statement = select(
            func.count()
        ).select_from(self.model)

        return self.db.scalar(statement) or 0

    # ==========================================
    # SEARCH / FILTER / SORT / PAGINATE
    # ==========================================

    def list_records(
        self,
        limit: int = 20,
        offset: int = 0,
        filters: dict | None = None,
        search: str | None = None,
        search_fields: list[str] | None = None,
        sort_by: str | None = None,
        sort_order: str = "asc",
        allowed_sort_fields: list[str] | None = None
    ):
        """
        Generic list function for enterprise APIs.

        Supports:
        - Pagination
        - Exact-match filters
        - Search across selected fields
        - Sorting using allowed fields
        """

        statement = select(self.model)

        # --------------------------------------
        # FILTERING
        # --------------------------------------

        if filters:

            for field_name, value in filters.items():

                if value is None:
                    continue

                if not hasattr(self.model, field_name):
                    continue

                column = getattr(self.model, field_name)

                statement = statement.where(
                    column == value
                )

        # --------------------------------------
        # SEARCH
        # --------------------------------------

        if search and search_fields:

            search_conditions = []

            for field_name in search_fields:

                if not hasattr(self.model, field_name):
                    continue

                column = getattr(self.model, field_name)

                search_conditions.append(
                    column.ilike(f"%{search}%")
                )

            if search_conditions:

                statement = statement.where(
                    or_(*search_conditions)
                )

        # --------------------------------------
        # SORTING
        # --------------------------------------

        if sort_by and allowed_sort_fields:

            if sort_by not in allowed_sort_fields:
                raise ValueError(
                    f"Unsupported sort field: {sort_by}"
                )

            if not hasattr(self.model, sort_by):
                raise ValueError(
                    f"Sort field does not exist: {sort_by}"
                )

            column = getattr(self.model, sort_by)

            if sort_order.lower() == "desc":
                statement = statement.order_by(column.desc())
            else:
                statement = statement.order_by(column.asc())

        else:

            # Stable default ordering by primary ID
            statement = statement.order_by(
                getattr(self.model, self.id_field).asc()
            )

        # --------------------------------------
        # PAGINATION
        # --------------------------------------

        statement = (
            statement
            .limit(limit)
            .offset(offset)
        )

        records = list(
            self.db.scalars(statement).all()
        )

        return records

    # ==========================================
    # COUNT WITH FILTERS AND SEARCH
    # ==========================================

    def count_records(
        self,
        filters: dict | None = None,
        search: str | None = None,
        search_fields: list[str] | None = None
    ):

        statement = select(
            func.count()
        ).select_from(self.model)

        # --------------------------------------
        # FILTERS
        # --------------------------------------

        if filters:

            for field_name, value in filters.items():

                if value is None:
                    continue

                if not hasattr(self.model, field_name):
                    continue

                column = getattr(self.model, field_name)

                statement = statement.where(
                    column == value
                )

        # --------------------------------------
        # SEARCH
        # --------------------------------------

        if search and search_fields:

            search_conditions = []

            for field_name in search_fields:

                if not hasattr(self.model, field_name):
                    continue

                column = getattr(self.model, field_name)

                search_conditions.append(
                    column.ilike(f"%{search}%")
                )

            if search_conditions:

                statement = statement.where(
                    or_(*search_conditions)
                )

        return self.db.scalar(statement) or 0

    # ==========================================
    # CREATE RECORD
    # ==========================================

    def create(self, data: dict | BaseModel):

        if isinstance(data, BaseModel):
            data = data.model_dump(mode="python")

        data = self._json_safe(data)

        try:

            record = self.model(**data)

            self.db.add(record)
            self.db.commit()
            self.db.refresh(record)

            return record

        except Exception:

            self.db.rollback()
            raise

    # ==========================================
    # UPDATE RECORD
    # ==========================================

    def update(
        self,
        record_id: Any,
        updates: dict | BaseModel
    ):

        record = self.get_by_id(record_id)

        if record is None:
            return None

        if isinstance(updates, BaseModel):

            updates = updates.model_dump(
                mode="python",
                exclude_unset=True
            )

        updates = self._json_safe(updates)

        try:

            for key, value in updates.items():

                if key == self.id_field:
                    continue

                if hasattr(record, key):
                    setattr(record, key, value)

            self.db.commit()
            self.db.refresh(record)

            return record

        except Exception:

            self.db.rollback()
            raise

    # ==========================================
    # DELETE RECORD
    # ==========================================

    def delete(self, record_id: Any):

        record = self.get_by_id(record_id)

        if record is None:
            return False

        try:

            self.db.delete(record)
            self.db.commit()

            return True

        except Exception:

            self.db.rollback()
            raise