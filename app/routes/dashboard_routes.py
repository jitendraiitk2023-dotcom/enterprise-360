from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.service.dashboard_service import get_dashboard_summary
from app.response_utils import success_response

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    summary = get_dashboard_summary(db)

    return success_response(
        data=summary,
        message="Dashboard summary retrieved successfully"
    )