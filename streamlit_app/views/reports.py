"""인사이트 리포트 자동 생성 페이지."""
from datetime import datetime, timedelta

import streamlit as st

from utils import mock_data


def _build_report(period_label: str, start: datetime, end: datetime) -> str:
    pv = mock_data.get_realtime_pv(48)
    rep = mock_data.get_reporter_ranking(7)
    sec = mock_data.get_section_overview()
    kw = mock_data.get_trending_keywords(3)
    arts = mock_data.get_top_articles(5)

    total_pv = int(pv["pageviews"].sum())
    total_uv = int(pv["unique_users"].sum())
    peak_row = pv.loc[pv["pageviews"].idxmax()]
    top3_kw = ", ".join(kw["keyword"].head(3).tolist())
    top3_sec = ", ".join(sec["section_name"].head(3).tolist())
    top_reporter = rep.iloc[0]

    md = f"""# 국민일보 콘텐츠 분석 리포트

**기간**: {start.strftime('%Y-%m-%d')} ~ {end.strftime('%Y-%m-%d')} ({period_label})
**생성일시**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 1. 핵심 지표 요약

| 지표 | 값 |
|------|----|
| 총 PV | {total_pv:,} |
| 순 방문자 | {total_uv:,} |
| 시간당 평균 PV | {int(pv['pageviews'].mean()):,} |
| 피크 시간대 | {peak_row['hour_bucket'].strftime('%m/%d %H시')} ({int(peak_row['pageviews']):,} PV) |

## 2. 트렌딩 키워드 TOP 3

해당 기간 가장 화제가 된 키워드는 **{top3_kw}** 순입니다.
이슈성 정치·경제 키워드와 IT/과학 분야의 AI/반도체 관련 키워드가 트래픽을 견인했습니다.

## 3. 섹션별 분석

상위 트래픽 섹션: **{top3_sec}**

| 섹션 | 총 PV | 기사 수 | 평균 체류시간(초) |
|------|------|--------|----------|
"""
    for _, row in sec.head(5).iterrows():
        md += f"| {row['section_name']} | {int(row['total_pv']):,} | {int(row['article_count'])} | {int(row['avg_duration'])} |\n"

    md += f"""
## 4. 기자별 성과 TOP 5

이번 기간 최우수 기자는 **{top_reporter['reporter_name']}** 기자입니다.

| 순위 | 기자명 | 기사 수 | 총 PV | 기사당 평균 PV |
|------|--------|--------|------|---------------|
"""
    for i, row in rep.head(5).iterrows():
        md += f"| {i+1} | {row['reporter_name']} | {int(row['article_count'])} | {int(row['total_pv']):,} | {int(row['avg_pv_per_article']):,} |\n"

    md += "\n## 5. 인기 기사 TOP 5\n\n"
    for _, row in arts.head(5).iterrows():
        md += f"- **{row['title']}** ({row['section']} / {row['reporter']}) — {int(row['pv']):,} PV\n"

    md += """

## 6. 인사이트 및 제안

1. **저녁 8~9시 피크 트래픽**: 해당 시간대 발행 기사의 PV가 평균 30% 이상 높음. 주요 기획 기사 발행 시간 조정 권장.
2. **상위 3개 섹션 집중도 55%**: 다른 섹션의 트래픽 다양화를 위한 기획 콘텐츠 필요.
3. **AI/반도체 키워드 강세**: IT/과학 섹션 내 관련 시리즈 기획 시 트래픽 추가 확보 가능.
4. **체류시간 양극화**: 라이프/문화 섹션은 체류시간이 길어 충성 독자 확보에 유리. 광고 노출 효율 개선 여지.

---

*본 리포트는 콘텐츠 데이터 AI 분석툴이 자동 생성하였습니다.*
"""
    return md


def render():
    st.title("📑 인사이트 리포트")
    st.caption("기간을 선택하면 AI가 자동으로 마크다운 리포트를 생성합니다.")

    c1, c2, c3 = st.columns([2, 2, 1])
    with c1:
        period_type = st.radio(
            "리포트 유형", ["주간", "월간", "커스텀"], horizontal=True
        )
    with c2:
        if period_type == "주간":
            end = datetime.now()
            start = end - timedelta(days=7)
            st.info(f"📅 {start.strftime('%Y-%m-%d')} ~ {end.strftime('%Y-%m-%d')}")
        elif period_type == "월간":
            end = datetime.now()
            start = end - timedelta(days=30)
            st.info(f"📅 {start.strftime('%Y-%m-%d')} ~ {end.strftime('%Y-%m-%d')}")
        else:
            date_range = st.date_input(
                "기간 선택",
                value=(datetime.now() - timedelta(days=7), datetime.now()),
            )
            if isinstance(date_range, tuple) and len(date_range) == 2:
                start = datetime.combine(date_range[0], datetime.min.time())
                end = datetime.combine(date_range[1], datetime.min.time())
            else:
                start = datetime.now() - timedelta(days=7)
                end = datetime.now()

    with c3:
        st.write("")
        st.write("")
        generate = st.button("🤖 리포트 생성", type="primary", use_container_width=True)

    if generate or st.session_state.get("_last_report_md"):
        if generate:
            with st.spinner("AI가 리포트를 작성 중입니다..."):
                import time as _t
                _t.sleep(1.0)
                md = _build_report(period_type, start, end)
                st.session_state._last_report_md = md
                st.session_state._last_report_meta = (period_type, start, end)
            st.success("리포트가 생성되었습니다.")

        md = st.session_state._last_report_md
        meta = st.session_state.get("_last_report_meta", (period_type, start, end))

        st.divider()
        tab1, tab2 = st.tabs(["📄 미리보기", "📝 마크다운 원본"])
        with tab1:
            st.markdown(md)
        with tab2:
            st.code(md, language="markdown")

        # 다운로드
        filename = f"report_{meta[1].strftime('%Y%m%d')}_{meta[2].strftime('%Y%m%d')}.md"
        st.download_button(
            "⬇️ 마크다운 다운로드", data=md, file_name=filename,
            mime="text/markdown", use_container_width=True,
        )
    else:
        st.info("위에서 기간을 선택하고 **'🤖 리포트 생성'** 버튼을 눌러주세요.")
