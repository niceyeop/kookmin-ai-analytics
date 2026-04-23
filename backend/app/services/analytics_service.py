import random
from datetime import datetime, timedelta


class AnalyticsService:
    """Mock 통합 분석 서비스"""

    async def recommend_main_articles(self, count: int = 10) -> dict:
        titles = [
            "[속보] 주요 경제 정책 발표 예정", "AI 반도체 시장 급성장 전망",
            "프로야구 개막전 하이라이트", "봄철 미세먼지 대응 가이드",
            "인기 드라마 시청률 경쟁", "부동산 시장 동향 분석",
            "글로벌 IT 기업 실적 발표", "교육 정책 변화 총정리",
            "건강한 식습관 가이드", "주말 여행지 추천 BEST 10",
        ]
        sections = ["경제", "IT", "스포츠", "사회", "연예", "부동산", "IT", "교육", "라이프", "여행"]
        reporters = ["김민수", "이지현", "박성준", "정유진", "최동욱",
                      "한서연", "오재혁", "신미래", "장태호", "윤채린"]

        data = []
        for i in range(min(count, len(titles))):
            score = round(random.uniform(50, 100), 1)
            data.append({
                "article_id": f"ART-2026-{random.randint(10000, 99999)}",
                "title": titles[i],
                "section": sections[i],
                "reporter_name": reporters[i],
                "recent_pv": random.randint(500, 5000),
                "recommendation_score": score,
            })
        data.sort(key=lambda x: x["recommendation_score"], reverse=True)
        return {"success": True, "data": data, "total_rows": len(data),
                "generated_at": datetime.now().isoformat()}

    async def get_retention_analysis(self, days: int = 30) -> dict:
        data = []
        now = datetime.now()
        for i in range(days):
            d = now - timedelta(days=days - i)
            sessions = random.randint(3000, 8000)
            data.append({
                "date": d.strftime("%Y-%m-%d"),
                "sessions": sessions,
                "pageviews": int(sessions * random.uniform(2, 4)),
                "pages_per_session": round(random.uniform(1.5, 4), 2),
                "avg_duration_sec": round(random.uniform(30, 120), 1),
                "bounce_rate": round(random.uniform(35, 70), 1),
            })
        return {"success": True, "data": data}

    async def compare_login_effect(self) -> dict:
        return {"success": True, "data": [
            {"user_type": "로그인", "total_pv": random.randint(30000, 60000),
             "avg_duration": round(random.uniform(80, 150), 1),
             "pages_per_session": round(random.uniform(3, 6), 2)},
            {"user_type": "비로그인", "total_pv": random.randint(100000, 200000),
             "avg_duration": round(random.uniform(30, 70), 1),
             "pages_per_session": round(random.uniform(1.2, 2.5), 2)},
        ]}
