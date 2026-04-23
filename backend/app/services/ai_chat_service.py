from datetime import datetime
from typing import Optional

from app.services.bigquery_service import BigQueryGA4Service


class AIChatService:
    """API 키 없이 테스트용 AI 응답을 반환하는 Mock 서비스"""

    def __init__(self):
        self.bq_service = BigQueryGA4Service()

    async def process_chat(self, user_message: str, user_id: str,
                           user_name: str = "사용자", user_department: str = "편집국",
                           chat_history: list = None) -> dict:

        intent = self._detect_intent(user_message)
        data = await self._fetch_data(intent)
        answer = self._generate_mock_answer(user_message, intent, data)

        return {
            "answer": answer,
            "tool_calls": [{"function": intent, "arguments": {}}] if intent else [],
            "query": user_message,
            "timestamp": datetime.now().isoformat(),
        }

    def _detect_intent(self, query: str) -> Optional[str]:
        intent_keywords = {
            "get_realtime_pv": ["실시간", "PV", "페이지뷰", "조회수", "트래픽", "현재"],
            "get_reporter_performance": ["기자", "내 기사", "성과", "랭킹", "순위", "많이 읽힌"],
            "get_section_analytics": ["섹션", "트렌드", "분야별", "카테고리"],
            "get_trending_keywords": ["키워드", "화제", "트렌딩", "인기"],
            "get_reader_journey": ["독자", "재방문", "여정", "리텐션", "세그먼트"],
            "get_optimal_publish_time": ["발행 시간", "최적", "언제", "시간대"],
            "recommend_main_articles": ["추천", "메인", "배치", "띄워야"],
        }
        for intent, keywords in intent_keywords.items():
            if any(kw in query for kw in keywords):
                return intent
        return None

    async def _fetch_data(self, intent: str) -> Optional[dict]:
        handler_map = {
            "get_realtime_pv": lambda: self.bq_service.get_realtime_pv(24),
            "get_reporter_performance": lambda: self.bq_service.get_reporter_performance(days=7),
            "get_section_analytics": lambda: self.bq_service.get_section_analytics(7),
            "get_trending_keywords": lambda: self.bq_service.get_trending_keywords(3),
            "get_reader_journey": lambda: self.bq_service.get_reader_journey(30),
            "get_optimal_publish_time": lambda: self.bq_service.get_optimal_publish_time(30),
            "recommend_main_articles": lambda: self.bq_service.get_realtime_pv(6),
        }
        handler = handler_map.get(intent)
        return await handler() if handler else None

    def _generate_mock_answer(self, query: str, intent: str, data: dict) -> str:
        if intent == "get_realtime_pv":
            rows = data.get("data", [])
            total_pv = sum(r["pageviews"] for r in rows)
            total_uv = sum(r["unique_users"] for r in rows)
            peak = max(rows, key=lambda x: x["pageviews"]) if rows else {}
            return f"""## 📊 실시간 PV 분석 리포트

**조회 기간:** 최근 24시간

### 핵심 지표
| 지표 | 수치 |
|------|------|
| 총 PV | {total_pv:,} |
| 순 방문자(UV) | {total_uv:,} |
| 피크 시간 | {peak.get('hour_bucket', 'N/A')} |
| 피크 PV | {peak.get('pageviews', 0):,} |

### 분석
- 출퇴근 시간대(8-9시, 18-20시)에 PV가 집중되는 패턴을 보입니다.
- 점심시간(12-13시)에도 소폭 상승하는 경향이 있습니다.

### 전략 제안
1. 주요 기사는 **오전 7시 30분 이전** 발행을 권장합니다.
2. 저녁 시간대 맞춤 콘텐츠(라이프, 연예) 배치를 고려해보세요.
"""

        elif intent == "get_reporter_performance":
            rows = data.get("data", [])[:5]
            table_rows = ""
            for i, r in enumerate(rows, 1):
                table_rows += f"| {i} | {r['reporter_name']} | {r['article_count']} | {r['total_pv']:,} | {r['avg_duration']:.1f}초 |\n"
            return f"""## 🏆 기자별 성과 분석 리포트

**조회 기간:** 최근 7일

### TOP 5 기자 (PV 기준)
| 순위 | 기자명 | 기사 수 | 총 PV | 평균 체류시간 |
|------|--------|---------|-------|--------------|
{table_rows}
### 분석
- 1위 기자는 기사당 평균 PV가 높아 콘텐츠 품질이 우수합니다.
- 체류시간이 긴 기자의 기사는 심층 분석 형태가 많습니다.

### 전략 제안
1. 상위 기자의 콘텐츠 작성 패턴을 분석하여 사내 공유를 권장합니다.
2. 체류시간이 높은 기사의 공통 특성을 파악해보세요.
"""

        elif intent == "get_section_analytics":
            rows = data.get("data", [])[:5]
            table_rows = ""
            for r in rows:
                table_rows += f"| {r['section_name']} | {r['total_pv']:,} | {r['avg_engagement_seconds']:.1f}초 | {r['bounce_rate']*100:.1f}% |\n"
            return f"""## 📈 섹션별 트렌드 분석

**조회 기간:** 최근 7일

### 섹션별 핵심 지표
| 섹션 | 총 PV | 평균 체류시간 | 이탈률 |
|------|-------|--------------|--------|
{table_rows}
### 분석
- 가장 PV가 높은 섹션은 독자 관심이 집중된 분야입니다.
- 이탈률이 낮은 섹션은 콘텐츠 만족도가 높다고 해석할 수 있습니다.

### 전략 제안
1. PV 상위 섹션의 콘텐츠를 메인에 우선 배치하세요.
2. 이탈률이 높은 섹션은 제목과 썸네일 개선을 검토해보세요.
"""

        elif intent == "get_trending_keywords":
            rows = data.get("data", [])[:10]
            kw_list = ", ".join([f"**{r['keyword']}**({r['total_pv']:,})" for r in rows])
            return f"""## 🔥 트렌딩 키워드 분석

**조회 기간:** 최근 3일

### TOP 10 키워드
{kw_list}

### 분석
- 현재 가장 주목받는 키워드를 중심으로 관련 기사를 배치하면 PV 상승을 기대할 수 있습니다.
- 상위 키워드 간 연관성을 파악하여 기획 기사를 작성해보세요.

### 전략 제안
1. 1~3위 키워드 관련 기사를 메인 상단에 배치하세요.
2. 상승 추세 키워드로 후속 기사를 준비하세요.
"""

        elif intent == "get_reader_journey":
            rows = data.get("data", [{}])
            d = rows[0] if rows else {}
            return f"""## 🧭 독자 여정 분석

**조회 기간:** 최근 30일

### 핵심 지표
| 지표 | 수치 |
|------|------|
| 전체 방문자 | {d.get('total_users', 0):,} |
| 재방문자 | {d.get('returning_users', 0):,} |
| 재방문율 | {d.get('return_rate', 0)*100:.1f}% |
| 세션당 페이지뷰 | {d.get('overall_avg_pages', 0):.1f} |
| 평균 체류시간 | {d.get('overall_avg_engagement_sec', 0):.1f}초 |

### 독자 세그먼트
| 세그먼트 | 인원 |
|----------|------|
| 일회성 방문자 | {d.get('one_time_visitors', 0):,} |
| 캐주얼 독자 (2~5회) | {d.get('casual_readers', 0):,} |
| 정기 독자 (6~15회) | {d.get('regular_readers', 0):,} |
| 헤비 독자 (15회+) | {d.get('heavy_readers', 0):,} |

### 전략 제안
1. 캐주얼 독자를 정기 독자로 전환하는 것이 핵심 과제입니다.
2. 뉴스레터 구독 유도로 재방문율을 높이세요.
"""

        elif intent == "get_optimal_publish_time":
            return """## ⏰ 최적 발행 시간 분석

**분석 기간:** 최근 30일

### 요일별 최적 시간대
| 요일 | 1순위 | 2순위 | 3순위 |
|------|-------|-------|-------|
| 월~금 | 오전 8시 | 오후 6시 | 낮 12시 |
| 토요일 | 오전 10시 | 오후 2시 | 오후 8시 |
| 일요일 | 오전 10시 | 오후 3시 | 오후 9시 |

### 분석
- 평일은 출근 시간(8시)이 가장 높은 PV를 기록합니다.
- 주말은 오전 10시가 피크이며, 평일 대비 전반적으로 PV가 낮습니다.

### 전략 제안
1. 주요 기사는 **평일 오전 7:30~8:00** 사이 발행하세요.
2. 주말용 콘텐츠(라이프, 여행)는 **토요일 오전 9:30** 발행을 권장합니다.
"""

        elif intent == "recommend_main_articles":
            return """## 🏠 메인 배치 추천 기사

**기준 시점:** 현재

### 추천 기사 TOP 5
| 순위 | 제목 | 섹션 | 추천 점수 |
|------|------|------|----------|
| 1 | [속보] 주요 경제 정책 발표 예정 | 경제 | 95.2 |
| 2 | AI 반도체 시장 급성장 전망 | IT | 88.7 |
| 3 | 프로야구 개막전 하이라이트 | 스포츠 | 82.3 |
| 4 | 봄철 미세먼지 대응 가이드 | 사회 | 78.9 |
| 5 | 인기 드라마 시청률 경쟁 | 연예 | 75.1 |

### 추천 기준
- 실시간 PV 상승률 × 1.0
- 체류시간 × 0.5
- 완독률(스크롤 깊이) × 0.3
- 공유수 × 2.0

### 전략 제안
1. 1~2위 기사를 메인 최상단에 배치하세요.
2. 섹션이 겹치지 않도록 다양성을 확보하세요.
"""

        else:
            return f"""안녕하세요! 국민일보 AI 데이터 분석 어시스턴트입니다.

다음과 같은 질문을 해보세요:

- **"실시간 PV 현황을 알려줘"** → PV 추이 분석
- **"이번 주 기자별 성과 랭킹은?"** → 기자 성과 리포트
- **"섹션별 트렌드를 분석해줘"** → 섹션 분석
- **"트렌딩 키워드를 보여줘"** → 인기 키워드
- **"독자 여정을 분석해줘"** → 재방문율, 세그먼트 분석
- **"기사 발행 최적 시간은?"** → 시간대별 PV 패턴
- **"메인에 띄울 기사를 추천해줘"** → 기사 배치 추천

현재 **테스트 모드**로 동작 중이며, 가상 데이터를 기반으로 분석합니다.
"""
