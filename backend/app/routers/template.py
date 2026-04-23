from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from sqlalchemy import select, update, delete
from app.db.database import get_db_session
from app.models.analytics import PromptTemplate

router = APIRouter()


class TemplateCreate(BaseModel):
    name: str
    description: Optional[str] = None
    category: str
    prompt_text: str
    variables: Optional[dict] = None
    schedule_cron: Optional[str] = None


class TemplateUpdate(BaseModel):
    name: Optional[str] = None
    prompt_text: Optional[str] = None


DEFAULT_TEMPLATES = [
    {"name": "내 기사 성과 리포트", "category": "article_report",
     "prompt_text": "{reporter_name} 기자의 최근 {days}일 기사 성과를 분석해줘.",
     "variables": {"reporter_name": "기자명", "days": "7"}},
    {"name": "섹션별 트렌드", "category": "section_trend",
     "prompt_text": "최근 {days}일간 섹션별 트렌드를 분석해줘.",
     "variables": {"days": "7"}},
    {"name": "독자 여정 분석", "category": "reader_journey",
     "prompt_text": "최근 {days}일간 독자 여정을 분석해줘.",
     "variables": {"days": "30"}},
    {"name": "경쟁 기사 비교", "category": "competitive",
     "prompt_text": "'{keyword}' 관련 기사들의 성과를 비교해줘.",
     "variables": {"keyword": "키워드"}},
    {"name": "최적 발행 시간", "category": "article_report",
     "prompt_text": "최근 {days}일 데이터로 최적 발행 시간을 분석해줘.",
     "variables": {"days": "30"}},
]


@router.get("/")
async def list_templates(category: Optional[str] = None):
    async with get_db_session() as session:
        query = select(PromptTemplate)
        if category:
            query = query.where(PromptTemplate.category == category)
        result = await session.execute(query.order_by(PromptTemplate.created_at.desc()))
        return {"templates": result.scalars().all()}


@router.post("/")
async def create_template(tmpl: TemplateCreate):
    async with get_db_session() as session:
        db = PromptTemplate(name=tmpl.name, description=tmpl.description,
            category=tmpl.category, prompt_text=tmpl.prompt_text,
            variables=tmpl.variables, schedule_cron=tmpl.schedule_cron,
            is_default=0, created_at=datetime.utcnow())
        session.add(db)
        await session.commit()
        await session.refresh(db)
    return {"id": db.id, "message": "등록 완료"}


@router.put("/{template_id}")
async def update_template(template_id: int, tmpl: TemplateUpdate):
    async with get_db_session() as session:
        data = {k: v for k, v in tmpl.dict().items() if v is not None}
        data["updated_at"] = datetime.utcnow()
        await session.execute(update(PromptTemplate).where(PromptTemplate.id == template_id).values(**data))
        await session.commit()
    return {"message": "수정 완료"}


@router.delete("/{template_id}")
async def delete_template(template_id: int):
    async with get_db_session() as session:
        result = await session.execute(select(PromptTemplate).where(PromptTemplate.id == template_id))
        tmpl = result.scalar_one_or_none()
        if not tmpl:
            raise HTTPException(404, "템플릿 없음")
        if tmpl.is_default:
            raise HTTPException(400, "기본 템플릿 삭제 불가")
        await session.execute(delete(PromptTemplate).where(PromptTemplate.id == template_id))
        await session.commit()
    return {"message": "삭제 완료"}


@router.post("/seed-defaults")
async def seed_defaults():
    async with get_db_session() as session:
        for t in DEFAULT_TEMPLATES:
            session.add(PromptTemplate(name=t["name"], category=t["category"],
                prompt_text=t["prompt_text"], variables=t["variables"],
                is_default=1, created_at=datetime.utcnow()))
        await session.commit()
    return {"message": f"{len(DEFAULT_TEMPLATES)}개 템플릿 생성"}
