from fastapi import APIRouter
from typing import Optional
from app.services.bigquery_service import BigQueryGA4Service

router = APIRouter()
bq_service = BigQueryGA4Service()


@router.get("/ranking")
async def get_ranking(days: int = 7, reporter_name: Optional[str] = None):
    return await bq_service.get_reporter_performance(reporter_name=reporter_name, days=days)
