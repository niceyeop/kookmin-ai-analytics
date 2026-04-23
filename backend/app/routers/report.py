from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.report_service import ReportService

router = APIRouter()
report_service = ReportService()


class CustomReportRequest(BaseModel):
    template_prompt: str
    variables: Optional[dict] = None


@router.get("/weekly")
async def weekly_report():
    return await report_service.generate_weekly_report()


@router.post("/custom")
async def custom_report(req: CustomReportRequest):
    return await report_service.generate_custom_report(req.template_prompt, req.variables)
