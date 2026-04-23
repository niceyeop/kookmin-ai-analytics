from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import get_settings
from app.db.database import init_db, close_db
from app.routers import chat, dashboard, realtime, reporter, template, report


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()


settings = get_settings()
app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, lifespan=lifespan)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

app.include_router(chat.router, prefix="/api/v1/chat", tags=["AI 챗"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["대시보드"])
app.include_router(realtime.router, prefix="/api/v1/realtime", tags=["실시간"])
app.include_router(reporter.router, prefix="/api/v1/reporter", tags=["기자"])
app.include_router(template.router, prefix="/api/v1/templates", tags=["템플릿"])
app.include_router(report.router, prefix="/api/v1/reports", tags=["리포트"])


@app.get("/health")
async def health():
    return {"status": "healthy", "service": settings.APP_NAME}
