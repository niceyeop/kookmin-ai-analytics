import random
from datetime import datetime, timedelta
from typing import Optional


class BigQueryGA4Service:
    """API 키 없이 테스트용 가짜 데이터를 반환하는 Mock 서비스"""

    def __init__(self):
        pass

    async def get_realtime_pv(self, hours: int = 24) -> dict:
        now = datetime.now()
        data = []
        for i in range(hours):
            t = now - timedelta(hours=hours - i)
            base_pv = random.randint(800, 3000)
            # 출퇴근 시간대 PV 높게
            if t.hour in [7, 8, 9, 12, 13, 18, 19, 20, 21]:
                base_pv = random.randint(2500, 5000)
            data.append({
                "hour_bucket": t.strftime("%Y-%m-%dT%H:00:00"),
                "pageviews": base_pv,
                "unique_users": int(base_pv * random.uniform(0.4, 0.7)),
                "engaged_sessions": int(base_pv * random.uniform(0.2, 0.5)),
            })
        return {"success": True, "data": data, "total_rows": len(data)}

    async def get_section_analytics(self, days: int = 7) -> dict:
        sections = ["정치", "경제", "사회", "국제", "문화", "스포츠", "IT", "오피니언", "연예", "라이프"]
        data = []
        for section in sections:
            pv = random.randint(5000, 80000)
            data.append({
                "section_name": section,
                "total_pv": pv,
                "unique_visitors": int(pv * random.uniform(0.3, 0.6)),
                "avg_engagement_seconds": round(random.uniform(30, 180), 1),
                "bounce_rate": round(random.uniform(0.3, 0.75), 3),
            })
        data.sort(key=lambda x: x["total_pv"], reverse=True)
        return {"success": True, "data": data, "total_rows": len(data)}

    async def get_reporter_performance(self, reporter_name: Optional[str] = None, days: int = 7) -> dict:
        reporters = ["김민수", "이지현", "박성준", "정유진", "최동욱",
                      "한서연", "오재혁", "신미래", "장태호", "윤채린",
                      "임경훈", "송지아", "강현우", "조은별", "배준서"]
        data = []
        for name in reporters:
            if reporter_name and name != reporter_name:
                continue
            article_count = random.randint(3, 25)
            total_pv = random.randint(5000, 120000)
            data.append({
                "reporter_name": name,
                "article_count": article_count,
                "total_pv": total_pv,
                "avg_duration": round(random.uniform(25, 180), 1),
                "total_unique_readers": int(total_pv * random.uniform(0.4, 0.7)),
                "avg_pv_per_article": round(total_pv / max(article_count, 1), 1),
            })
        data.sort(key=lambda x: x["total_pv"], reverse=True)
        return {"success": True, "data": data, "total_rows": len(data)}

    async def get_trending_keywords(self, days: int = 3) -> dict:
        keyword_pool = [
            "총선", "부동산", "금리", "AI", "반도체", "삼성전자", "대통령",
            "날씨", "주가", "환율", "코스피", "유가", "북한", "미중갈등",
            "교육", "의대", "전세사기", "기후변화", "손흥민", "BTS",
            "챗GPT", "자율주행", "로봇", "우주", "양자컴퓨터", "메타버스",
            "건강보험", "연금개혁", "청년정책", "스타트업", "넷플릭스",
            "올림픽", "월드컵", "K팝", "드라마", "영화", "맛집",
            "여행", "제주도", "서울", "인구감소", "저출산", "고령화",
            "전기차", "배터리", "수소", "태양광", "ESG", "탄소중립"
        ]
        data = []
        selected = random.sample(keyword_pool, min(40, len(keyword_pool)))
        for kw in selected:
            pv = random.randint(500, 50000)
            data.append({
                "keyword": kw,
                "frequency": random.randint(5, 200),
                "total_pv": pv,
            })
        data.sort(key=lambda x: x["total_pv"], reverse=True)
        return {"success": True, "data": data, "total_rows": len(data)}

    async def get_reader_journey(self, days: int = 30) -> dict:
        total_users = random.randint(50000, 200000)
        returning = int(total_users * random.uniform(0.2, 0.4))
        return {
            "success": True,
            "data": [{
                "total_users": total_users,
                "returning_users": returning,
                "return_rate": round(returning / total_users, 3),
                "overall_avg_pages": round(random.uniform(1.5, 4.5), 2),
                "overall_avg_engagement_sec": round(random.uniform(40, 150), 1),
                "one_time_visitors": total_users - returning,
                "casual_readers": int(returning * 0.5),
                "regular_readers": int(returning * 0.35),
                "heavy_readers": int(returning * 0.15),
            }],
            "total_rows": 1,
        }

    async def get_optimal_publish_time(self, days: int = 30) -> dict:
        day_names = ["일", "월", "화", "수", "목", "금", "토"]
        data = []
        for dow in range(1, 8):
            for hour in range(24):
                pv = random.randint(100, 1000)
                if hour in [7, 8, 9, 12, 18, 19, 20, 21] and dow in [2, 3, 4, 5, 6]:
                    pv = random.randint(2000, 5000)
                data.append({
                    "day_of_week": dow,
                    "day_name": day_names[dow - 1],
                    "hour_of_day": hour,
                    "pageviews": pv,
                    "unique_users": int(pv * random.uniform(0.4, 0.7)),
                })
        data.sort(key=lambda x: x["pageviews"], reverse=True)
        return {"success": True, "data": data, "total_rows": len(data)}
