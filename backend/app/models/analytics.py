from sqlalchemy import Column, Integer, String, DateTime, Float, Text, JSON
from datetime import datetime
from app.db.database import Base


class PromptTemplate(Base):
    __tablename__ = "prompt_templates"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    category = Column(String(50))
    prompt_text = Column(Text, nullable=False)
    variables = Column(JSON)
    is_default = Column(Integer, default=0)
    schedule_cron = Column(String(50), nullable=True)
    created_by = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)


class InsightReport(Base):
    __tablename__ = "insight_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(300), nullable=False)
    report_type = Column(String(50))
    template_id = Column(Integer, nullable=True)
    content_markdown = Column(Text)
    summary = Column(Text)
    key_metrics = Column(JSON)
    charts_data = Column(JSON)
    generated_at = Column(DateTime, default=datetime.utcnow)
    period_start = Column(DateTime)
    period_end = Column(DateTime)


class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String(100), index=True)
    user_id = Column(String(100), index=True)
    role = Column(String(20))
    message = Column(Text, nullable=False)
    query_type = Column(String(50))
    sql_generated = Column(Text, nullable=True)
    metadata_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
