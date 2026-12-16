
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.service.search_service import search_enterprise_data
from app.response_utils import success_response

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(
    q: str = Query(..., min_length=1, description="Search term"),
    db: Session = Depends(get_db)
):
    results = search_enterprise_data(db, q)

    return success_response(
        data={
            "query": q,
            "total_results": len(results),
            "results": results
        },
        message="Search completed successfully"
    )
