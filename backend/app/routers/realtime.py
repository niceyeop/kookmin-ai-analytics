from fastapi import APIRouter
from app.services.bigquery_service import BigQueryGA4Service

router = APIRouter()
bq_service = BigQueryGA4Service()


@router.get("/pv")
async def get_realtime_pv(hours: int = 24):
    return await bq_service.get_realtime_pv(hours)


@router.get("/trending-keywords")
async def get_trending(days: int = 3):
    return await bq_service.get_trending_keywords(days)
