# 국민일보 콘텐츠 데이터 AI 분석툴

자연어 기반 AI 데이터 분석 도구입니다. 기자, 편집자, 데스크가 자연어로 질문하면 PV, 체류시간, 독자 여정 등을 분석하여 인사이트를 제공합니다.

---

## 주요 기능

1. **AI 자연어 분석 챗** - 자연어 질의로 데이터 분석 및 인사이트 제공
2. **실시간 대시보드** - PV 추이, 섹션별 분석, 기자별 성과 랭킹, 트렌딩 키워드
3. **프롬프트 템플릿** - 자주 쓰는 분석 요청을 템플릿으로 저장하고 빠르게 실행
4. **인사이트 리포트** - 주간/커스텀 리포트 AI 자동 생성 및 마크다운 다운로드
5. **MCP 프로토콜** - CMS 연동 표준 인터페이스

---

## 기술 스택

- **Backend**: FastAPI, SQLAlchemy, PostgreSQL (테스트 시 SQLite)
- **AI**: OpenAI GPT-4o-mini / Google Gemini 1.5 Flash
- **Data**: Google BigQuery (GA4), 네이버 CP 크롤링
- **GUI**: Streamlit
- **Frontend**: React, TypeScript, Recharts
- **Infra**: Docker Compose

---

## 빠른 시작 (API 키 없이 테스트)

### 사전 설치

- **Python 3.10+**: https://www.python.org/downloads/
- **Git**: https://git-scm.com/downloads/

### 1. 저장소 내려받기

    git clone https://github.com/niceyeop/kookmin-ai-analytics.git

### 2. 백엔드 패키지 설치

    cd kookmin-ai-analytics/backend
    pip install fastapi uvicorn pydantic pydantic-settings sqlalchemy aiosqlite python-dotenv

### 3. Mock 모드 활성화

    python enable_mock.py

### 4. config를 Mock 버전으로 교체

Windows:

    copy app\config.py app\config.py.real
    copy app\config_mock.py app\config.py

Mac/Linux:

    cp app/config.py app/config.py.real
    cp app/config_mock.py app/config.py

### 5. 백엔드 서버 시작

    python -m uvicorn app.main:app --reload --port 8000

### 6. GUI 실행 (터미널을 새로 열기)

    pip install streamlit requests pandas
    cd kookmin-ai-analytics/streamlit_app
    python -m streamlit run app.py

### 7. 접속

- API 문서: http://localhost:8000/docs
- GUI 화면: http://localhost:8501

---

## 실제 운영 환경 (API 키 사용)

### 1. 환경 변수 설정

    copy .env.example .env

`.env` 파일을 열고 아래 키를 입력합니다:

| 키 | 설명 | 발급처 |
|----|------|--------|
| OPENAI_API_KEY | AI 분석 챗, 리포트 생성 | https://platform.openai.com |
| GCP_PROJECT_ID | BigQuery 프로젝트 | https://console.cloud.google.com |
| GA4_PROPERTY_ID | GA4 속성 ID | Google Analytics 관리자 |
| DB_PASSWORD | PostgreSQL 비밀번호 | 자유 설정 |
| GOOGLE_GEMINI_API_KEY | (선택) Gemini 모델 사용 시 | https://aistudio.google.com |

GCP 서비스 계정 JSON 키 파일은 `credentials/gcp-key.json`에 저장합니다.

### 2. Mock 모드 해제

    cd backend
    python enable_mock.py --restore
    copy app\config.py.real app\config.py

### 3. Docker로 실행

    docker-compose up -d

- API: http://localhost:8000/docs
- Frontend: http://localhost:3000

---

## 프로젝트 구조

    kookmin-ai-analytics/
    +-- backend/
    |   +-- app/
    |   |   +-- main.py              # FastAPI 엔트리포인트
    |   |   +-- config.py            # 환경설정
    |   |   +-- models/              # DB 모델 (Article, PageView 등)
    |   |   +-- routers/             # API 엔드포인트
    |   |   |   +-- chat.py          # AI 대화형 챗
    |   |   |   +-- dashboard.py     # 대시보드
    |   |   |   +-- realtime.py      # 실시간 PV
    |   |   |   +-- reporter.py      # 기자별 성과
    |   |   |   +-- template.py      # 프롬프트 템플릿
    |   |   |   +-- report.py        # 인사이트 리포트
    |   |   +-- services/            # 비즈니스 로직
    |   |   |   +-- ai_chat_service.py
    |   |   |   +-- bigquery_service.py
    |   |   |   +-- analytics_service.py
    |   |   |   +-- mcp_service.py
    |   |   |   +-- report_service.py
    |   |   |   +-- naver_crawler.py
    |   |   +-- schemas/             # Pydantic 스키마
    |   |   +-- db/                  # 데이터베이스 설정
    |   +-- Dockerfile
    |   +-- requirements.txt
    +-- streamlit_app/               # Streamlit GUI
    |   +-- app.py                   # 메인 앱
    |   +-- pages/
    |       +-- dashboard.py         # 대시보드 페이지
    |       +-- chat.py              # AI 챗 페이지
    |       +-- templates.py         # 템플릿 페이지
    |       +-- reports.py           # 리포트 페이지
    +-- frontend/                    # React 프론트엔드
    +-- docker-compose.yml
    +-- .env.example
    +-- README.md

---

## AI 챗 사용 예시

    "실시간 PV 현황을 알려줘"
    "이번 주 기자별 PV 랭킹을 보여줘"
    "섹션별 트렌드를 분석해줘"
    "트렌딩 키워드를 보여줘"
    "최근 30일간 독자 여정을 분석해줘"
    "기사 발행 최적 시간대를 분석해줘"
    "메인에 띄울 기사를 추천해줘"

---

## 개발 정보

- **프로젝트**: 2026년 디지털 미디어 서비스 개발 지원 사업
- **신청 언론사**: 국민일보
- **서비스명**: 콘텐츠 데이터 AI 분석툴
