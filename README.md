# 국민일보 콘텐츠 데이터 AI 분석툴

## 기술 스택
- Backend: FastAPI, SQLAlchemy, PostgreSQL, Redis
- AI: OpenAI GPT-4o-mini / Google Gemini 1.5 Flash
- Data: Google BigQuery (GA4), 네이버 CP
- Frontend: React, TypeScript, Recharts
- Infra: Docker Compose

## 빠른 시작
    copy .env.example .env
    (API 키 입력)
    docker-compose up -d

- API 문서: http://localhost:8000/docs
- Frontend: http://localhost:3000

## 주요 기능
1. AI 자연어 분석 챗
2. 실시간 대시보드 (PV, 섹션, 기자별 성과, 키워드)
3. 프롬프트 템플릿 관리
4. 인사이트 리포트 자동 생성
5. MCP 프로토콜 (CMS 연동)
