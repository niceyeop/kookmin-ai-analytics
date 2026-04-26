"""백엔드 없이 동작하도록 시드 기반 Mock 데이터를 생성하는 모듈."""
from __future__ import annotations

import hashlib
import random
from datetime import datetime, timedelta

import pandas as pd
import streamlit as st


SECTIONS = ["정치", "경제", "사회", "국제", "문화", "스포츠", "IT/과학", "오피니언", "라이프", "연예"]
REPORTERS = [
    "김민수", "이영희", "박철수", "정수진", "최지훈", "윤서연", "강도현", "임지민",
    "한소희", "송민재", "오하늘", "장유진", "배현우", "신예린", "조은비",
]
KEYWORDS = [
    "AI", "반도체", "환율", "총선", "부동산", "전기차", "OTT", "K-팝", "월드컵", "환경",
    "금리", "주식시장", "메타버스", "기후변화", "백신", "스타트업", "수출", "교육개혁", "물가", "취업",
]
TITLE_TEMPLATES = [
    "{kw} 시장, 사상 최고치 경신",
    "[단독] {kw} 관련 정부 새 정책 발표",
    "전문가가 본 {kw}의 미래",
    "{kw} 논란, 그 진실은?",
    "{kw} 업계 지각변동 시작됐다",
    "오늘의 {kw}: 핵심 정리",
]


def _seed_for_today() -> int:
    """날짜별로 일관된 시드를 만들어 같은 날엔 동일한 데이터를 반환."""
    today = datetime.now().strftime("%Y-%m-%d")
    return int(hashlib.md5(today.encode()).hexdigest()[:8], 16)


@st.cache_data(ttl=300)
def get_realtime_pv(hours: int = 24) -> pd.DataFrame:
    """시간대별 PV/UV Mock 데이터."""
    rng = random.Random(_seed_for_today() + hours)
    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    rows = []
    for i in range(hours, 0, -1):
        ts = now - timedelta(hours=i)
        # 시간대별 트래픽 패턴 (오전 9시, 오후 12시, 18시, 21시 피크)
        h = ts.hour
        base = 8000
        pattern = {7: 1.6, 8: 2.0, 9: 2.4, 10: 2.0, 11: 1.7, 12: 2.2,
                   13: 1.9, 14: 1.6, 15: 1.5, 16: 1.6, 17: 1.8, 18: 2.3,
                   19: 2.1, 20: 2.5, 21: 2.6, 22: 2.0, 23: 1.4,
                   0: 0.9, 1: 0.6, 2: 0.4, 3: 0.3, 4: 0.3, 5: 0.5, 6: 1.0}
        mult = pattern.get(h, 1.0) * rng.uniform(0.85, 1.15)
        pv = int(base * mult)
        uv = int(pv * rng.uniform(0.55, 0.72))
        rows.append({"hour_bucket": ts, "pageviews": pv, "unique_users": uv})
    return pd.DataFrame(rows)


@st.cache_data(ttl=300)
def get_trending_keywords(days: int = 3) -> pd.DataFrame:
    rng = random.Random(_seed_for_today() + days * 10)
    rows = []
    for kw in KEYWORDS:
        rows.append({
            "keyword": kw,
            "total_pv": rng.randint(15_000, 280_000),
            "article_count": rng.randint(5, 80),
        })
    df = pd.DataFrame(rows).sort_values("total_pv", ascending=False).reset_index(drop=True)
    return df


@st.cache_data(ttl=300)
def get_section_overview() -> pd.DataFrame:
    rng = random.Random(_seed_for_today() + 7)
    rows = []
    for s in SECTIONS:
        rows.append({
            "section_name": s,
            "total_pv": rng.randint(180_000, 2_400_000),
            "article_count": rng.randint(40, 320),
            "avg_duration": rng.randint(45, 220),
        })
    df = pd.DataFrame(rows).sort_values("total_pv", ascending=False).reset_index(drop=True)
    return df


@st.cache_data(ttl=300)
def get_reporter_ranking(days: int = 7) -> pd.DataFrame:
    rng = random.Random(_seed_for_today() + days)
    rows = []
    for r in REPORTERS:
        article_count = rng.randint(3, 30) * max(1, days // 7 if days >= 7 else 1)
        avg_pv = rng.randint(3_000, 45_000)
        rows.append({
            "reporter_name": r,
            "article_count": article_count,
            "total_pv": article_count * avg_pv,
            "avg_duration": rng.randint(60, 240),
            "avg_pv_per_article": avg_pv,
        })
    df = pd.DataFrame(rows).sort_values("total_pv", ascending=False).reset_index(drop=True)
    return df


@st.cache_data(ttl=300)
def get_top_articles(limit: int = 20) -> pd.DataFrame:
    rng = random.Random(_seed_for_today() + 99)
    rows = []
    for i in range(limit):
        kw = rng.choice(KEYWORDS)
        rows.append({
            "rank": i + 1,
            "title": rng.choice(TITLE_TEMPLATES).format(kw=kw),
            "section": rng.choice(SECTIONS),
            "reporter": rng.choice(REPORTERS),
            "pv": rng.randint(20_000, 500_000),
            "duration": rng.randint(40, 300),
            "published_at": (datetime.now() - timedelta(hours=rng.randint(1, 72))).strftime("%Y-%m-%d %H:%M"),
        })
    return pd.DataFrame(rows).sort_values("pv", ascending=False).reset_index(drop=True)


@st.cache_data(ttl=300)
def get_hourly_publish_performance() -> pd.DataFrame:
    rng = random.Random(_seed_for_today() + 33)
    rows = []
    for h in range(24):
        # 오전 9시, 18시 발행이 PV가 높은 패턴
        base = 6000 + abs(12 - h) * -120
        bonus = 4000 if h in (8, 9, 17, 18, 20) else 0
        rows.append({
            "hour": h,
            "avg_pv": max(2000, base + bonus + rng.randint(-1500, 1500)),
            "article_count": rng.randint(10, 80),
        })
    return pd.DataFrame(rows)


# ── AI 챗 응답 시뮬레이션 ─────────────────────────────────────────
def simulate_ai_response(prompt: str) -> dict:
    """간단한 키워드 매칭 기반 가짜 AI 응답."""
    p = prompt.lower()
    if any(k in prompt for k in ["실시간", "PV", "방문"]):
        df = get_realtime_pv(24)
        total = int(df["pageviews"].sum())
        peak = df.loc[df["pageviews"].idxmax()]
        return {
            "type": "realtime_pv",
            "answer": (
                f"최근 24시간 동안 총 **{total:,} PV**가 발생했습니다.\n\n"
                f"피크 시간은 **{peak['hour_bucket'].strftime('%H시')}**대로 "
                f"**{int(peak['pageviews']):,} PV**를 기록했습니다.\n\n"
                "전반적으로 저녁 8~9시 시간대 트래픽이 가장 활발한 패턴입니다."
            ),
            "data": df,
        }
    if "기자" in prompt or "랭킹" in prompt:
        df = get_reporter_ranking(7)
        top = df.iloc[0]
        return {
            "type": "reporter",
            "answer": (
                f"이번 주 기자별 PV 1위는 **{top['reporter_name']}** 기자입니다.\n"
                f"- 기사 수: {int(top['article_count'])}건\n"
                f"- 총 PV: {int(top['total_pv']):,}\n"
                f"- 기사당 평균 PV: {int(top['avg_pv_per_article']):,}\n\n"
                "상위 5명의 평균 PV가 전체 평균 대비 약 3배 높습니다."
            ),
            "data": df.head(10),
        }
    if "섹션" in prompt or "트렌드" in prompt:
        df = get_section_overview()
        top = df.iloc[0]
        return {
            "type": "section",
            "answer": (
                f"섹션별 PV 1위는 **{top['section_name']}**({int(top['total_pv']):,} PV)입니다.\n\n"
                "상위 3개 섹션이 전체 트래픽의 약 55%를 차지하고 있어, "
                "주요 섹션 집중도가 높은 편입니다. 라이프/문화 섹션은 체류시간이 상대적으로 길어 "
                "독자 충성도가 높은 콘텐츠로 평가됩니다."
            ),
            "data": df,
        }
    if "키워드" in prompt or "트렌딩" in prompt:
        df = get_trending_keywords(3)
        top3 = ", ".join(df["keyword"].head(3).tolist())
        return {
            "type": "keyword",
            "answer": (
                f"최근 3일간 트렌딩 키워드는 **{top3}** 순입니다.\n\n"
                "상위 키워드는 정치·경제 이슈 관련 비중이 높으며, "
                "AI/반도체 관련 키워드가 IT/과학 섹션의 트래픽을 견인하고 있습니다."
            ),
            "data": df.head(10),
        }
    if "시간" in prompt or "발행" in prompt or "최적" in prompt:
        df = get_hourly_publish_performance()
        best = df.loc[df["avg_pv"].idxmax()]
        return {
            "type": "publish_time",
            "answer": (
                f"기사 발행 최적 시간대는 **{int(best['hour'])}시**로, "
                f"평균 **{int(best['avg_pv']):,} PV**를 기록합니다.\n\n"
                "오전 8~9시(출근), 오후 6시(퇴근), 저녁 8시(여가) 시간대 발행 기사가 "
                "다른 시간대 대비 평균 30% 이상 높은 PV를 보입니다."
            ),
            "data": df,
        }
    if "추천" in prompt or "메인" in prompt:
        df = get_top_articles(10)
        return {
            "type": "recommend",
            "answer": (
                "현재 트래픽이 급상승 중인 기사 중 메인에 배치할 만한 후보입니다. "
                "PV·체류시간을 종합 점수로 환산한 상위 10건을 추천드립니다."
            ),
            "data": df,
        }
    # default
    df = get_realtime_pv(24)
    total = int(df["pageviews"].sum())
    return {
        "type": "default",
        "answer": (
            f"질문하신 내용을 분석한 결과, 최근 24시간 동안 사이트 전체 PV는 **{total:,}**입니다.\n\n"
            "더 구체적인 분석을 원하시면 다음과 같이 질문해보세요:\n"
            "- '실시간 PV 현황을 알려줘'\n"
            "- '이번 주 기자별 랭킹을 보여줘'\n"
            "- '섹션별 트렌드를 분석해줘'\n"
            "- '트렌딩 키워드를 보여줘'\n"
            "- '기사 발행 최적 시간대를 분석해줘'"
        ),
        "data": None,
    }
