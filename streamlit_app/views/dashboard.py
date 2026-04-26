"""실시간 대시보드 페이지 (Standalone Mock 데이터 버전)."""
import pandas as pd
import plotly.express as px
import streamlit as st

from utils import mock_data


def render():
    st.title("📊 실시간 대시보드")
    st.caption("Mock 데이터 기반 데모 대시보드입니다. 매일 자정에 데이터가 갱신됩니다.")

    # 시간 범위 선택
    col_h1, col_h2 = st.columns([4, 1])
    with col_h2:
        hours = st.selectbox(
            "조회 범위", [6, 12, 24, 48], index=2, format_func=lambda x: f"최근 {x}시간"
        )

    # ── 실시간 PV ──────────────────────────────────────
    pv_data = mock_data.get_realtime_pv(hours)

    total_pv = int(pv_data["pageviews"].sum())
    total_uv = int(pv_data["unique_users"].sum())
    peak_row = pv_data.loc[pv_data["pageviews"].idxmax()]
    avg_pv = int(pv_data["pageviews"].mean())

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("총 PV", f"{total_pv:,}", delta=f"+{int(total_pv*0.08):,}")
    k2.metric("순 방문자", f"{total_uv:,}", delta=f"+{int(total_uv*0.05):,}")
    k3.metric("피크 PV", f"{int(peak_row['pageviews']):,}",
              delta=peak_row["hour_bucket"].strftime("%H시"))
    k4.metric("시간당 평균", f"{avg_pv:,}")

    st.subheader("시간대별 PV / UV 추이")
    fig = px.area(
        pv_data, x="hour_bucket", y=["pageviews", "unique_users"],
        labels={"hour_bucket": "시간", "value": "수치", "variable": "지표"},
        color_discrete_map={"pageviews": "#1f77b4", "unique_users": "#ff7f0e"},
    )
    fig.update_layout(
        height=380, margin=dict(l=10, r=10, t=10, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── 키워드 + 섹션 ─────────────────────────────────
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("🔥 트렌딩 키워드 TOP 15")
        kw_data = mock_data.get_trending_keywords(3).head(15)
        fig_kw = px.bar(
            kw_data, x="total_pv", y="keyword", orientation="h",
            color="total_pv", color_continuous_scale="Reds",
            labels={"total_pv": "PV", "keyword": "키워드"},
        )
        fig_kw.update_layout(
            height=480, margin=dict(l=10, r=10, t=10, b=10),
            yaxis={"categoryorder": "total ascending"}, coloraxis_showscale=False,
        )
        st.plotly_chart(fig_kw, use_container_width=True)

    with col_right:
        st.subheader("📂 섹션별 트래픽")
        sec_data = mock_data.get_section_overview()
        fig_sec = px.bar(
            sec_data, x="section_name", y="total_pv",
            color="total_pv", color_continuous_scale="Blues",
            labels={"section_name": "섹션", "total_pv": "총 PV"},
        )
        fig_sec.update_layout(
            height=480, margin=dict(l=10, r=10, t=10, b=10),
            coloraxis_showscale=False,
        )
        st.plotly_chart(fig_sec, use_container_width=True)

        with st.expander("섹션별 상세 데이터"):
            st.dataframe(
                sec_data.rename(columns={
                    "section_name": "섹션", "total_pv": "총 PV",
                    "article_count": "기사 수", "avg_duration": "평균 체류시간(초)",
                }),
                use_container_width=True, hide_index=True,
            )

    st.divider()

    # ── 기자별 랭킹 ──────────────────────────────────
    st.subheader("🏆 기자별 성과 랭킹")
    col_r1, col_r2 = st.columns([4, 1])
    with col_r2:
        days = st.selectbox(
            "기간", [1, 7, 30], index=1,
            format_func=lambda x: {1: "오늘", 7: "이번 주", 30: "이번 달"}[x],
        )

    rep_data = mock_data.get_reporter_ranking(days).head(15)

    tab1, tab2 = st.tabs(["📋 표", "📊 차트"])
    with tab1:
        display_df = rep_data[[
            "reporter_name", "article_count", "total_pv",
            "avg_duration", "avg_pv_per_article",
        ]].copy()
        display_df.columns = ["기자명", "기사 수", "총 PV", "평균 체류시간(초)", "기사당 PV"]
        display_df.index = range(1, len(display_df) + 1)
        display_df.index.name = "순위"
        st.dataframe(
            display_df, use_container_width=True, height=420,
            column_config={
                "총 PV": st.column_config.NumberColumn(format="%d"),
                "기사당 PV": st.column_config.ProgressColumn(
                    format="%d",
                    min_value=0,
                    max_value=int(display_df["기사당 PV"].max()),
                ),
            },
        )

    with tab2:
        fig_rep = px.bar(
            rep_data.sort_values("total_pv"), x="total_pv", y="reporter_name",
            orientation="h", color="total_pv", color_continuous_scale="Viridis",
            labels={"total_pv": "총 PV", "reporter_name": "기자"},
        )
        fig_rep.update_layout(
            height=500, margin=dict(l=10, r=10, t=10, b=10),
            coloraxis_showscale=False,
        )
        st.plotly_chart(fig_rep, use_container_width=True)

    st.divider()

    # ── 인기 기사 TOP 10 ─────────────────────────────
    st.subheader("📰 인기 기사 TOP 10")
    top_articles = mock_data.get_top_articles(10)
    st.dataframe(
        top_articles.rename(columns={
            "rank": "순위", "title": "제목", "section": "섹션",
            "reporter": "기자", "pv": "PV", "duration": "체류시간(초)",
            "published_at": "발행시각",
        }),
        use_container_width=True, hide_index=True, height=400,
        column_config={
            "PV": st.column_config.NumberColumn(format="%d"),
        },
    )
