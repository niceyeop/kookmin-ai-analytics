import asyncio
from fastapi import APIRouter
from app.services.bigquery_service import BigQueryGA4Service
from app.services.analytics_service import AnalyticsService

router = APIRouter()
bq_service = BigQueryGA4Service()
analytics_service = AnalyticsService()


@router.get("/overview")
async def get_dashboard_overview():
    pv, sections, keywords, journey = await asyncio.gather(
        bq_service.get_realtime_pv(24), bq_service.get_section_analytics(1),
        bq_service.get_trending_keywords(1), bq_service.get_reader_journey(30))
    return {"realtime_pv": pv, "sections": sections, "keywords": keywords, "journey": journey}


@router.get("/retention")
async def get_retention(days: int = 30):
    return await analytics_service.get_retention_analysis(days)


@router.get("/login-effect")
async def get_login_effect():
    return await analytics_service.compare_login_effect()
