from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    article_id = Column(String(50), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    subtitle = Column(String(500))
    reporter_id = Column(Integer, ForeignKey("reporters.id"), index=True)
    section = Column(String(100), index=True)
    category = Column(String(100))
    content_length = Column(Integer)
    published_at = Column(DateTime, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow)
    url = Column(Text)
    thumbnail_url = Column(Text)

    reporter = relationship("Reporter", back_populates="articles")
    pageviews = relationship("PageView", back_populates="article")


class Reporter(Base):
    __tablename__ = "reporters"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    department = Column(String(100))
    email = Column(String(200))
    cms_user_id = Column(String(50), unique=True)

    articles = relationship("Article", back_populates="reporter")


class PageView(Base):
    __tablename__ = "pageviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    article_id = Column(String(50), ForeignKey("articles.article_id"), index=True)
    session_id = Column(String(100), index=True)
    user_id = Column(String(100), index=True, nullable=True)
    timestamp = Column(DateTime, index=True, default=datetime.utcnow)
    duration_seconds = Column(Float)
    scroll_depth = Column(Float)
    referrer_source = Column(String(50))
    referrer_url = Column(Text)
    device_type = Column(String(20))
    exit_page = Column(String(200))
    shared = Column(Integer, default=0)
    clicked_internal_links = Column(Integer, default=0)
    clicked_related_articles = Column(Integer, default=0)
    commented = Column(Integer, default=0)

    article = relationship("Article", back_populates="pageviews")


class ReaderSegment(Base):
    __tablename__ = "reader_segments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(100), index=True)
    segment_type = Column(String(50))
    preferred_sections = Column(Text)
    preferred_reporters = Column(Text)
    avg_session_duration = Column(Float)
    avg_pages_per_session = Column(Float)
    visit_frequency_days = Column(Float)
    last_visit = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
