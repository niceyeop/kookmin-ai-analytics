import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"


def render():
    st.title("📊 실시간 대시보드")

    # 시간 범위 선택
    col_header1, col_header2 = st.columns([3, 1])
    with col_header2:
        hours = st.selectbox("조회 범위", [6, 12, 24, 48], index=2, format_func=lambda x: f"{x}시간")

    # ── 실시간 PV ──
    try:
        pv_res = requests.get(f"{API_BASE}/api/v1/realtime/pv", params={"hours": hours}).json()
        if pv_res.get("success"):
            pv_data = pd.DataFrame(pv_res["data"])
            pv_data["hour_bucket"] = pd.to_datetime(pv_data["hour_bucket"])
            pv_data = pv_data.sort_values("hour_bucket")

            # KPI 카드
            total_pv = pv_data["pageviews"].sum()
            total_uv = pv_data["unique_users"].sum()
            peak_row = pv_data.loc[pv_data["pageviews"].idxmax()]
            avg_pv = int(pv_data["pageviews"].mean())

            k1, k2, k3, k4 = st.columns(4)
            k1.metric("총 PV", f"{total_pv:,}")
            k2.metric("순 방문자", f"{total_uv:,}")
            k3.metric("피크 PV", f"{int(peak_row['pageviews']):,}")
            k4.metric("시간당 평균", f"{avg_pv:,}")

            # PV 차트
            st.subheader("시간대별 PV 추이")
            chart_data = pv_data.set_index("hour_bucket")[["pageviews", "unique_users"]]
            chart_data.columns = ["페이지뷰", "순방문자"]
            st.area_chart(chart_data, use_container_width=True, height=350)
    except Exception as e:
        st.error(f"PV 데이터 로드 실패: {e}")

    st.divider()

    # ── 2단 레이아웃: 키워드 + 섹션 ──
    col_left, col_right = st.columns(2)

    # 트렌딩 키워드
    with col_left:
        st.subheader("🔥 트렌딩 키워드")
        try:
            kw_res = requests.get(f"{API_BASE}/api/v1/realtime/trending-keywords", params={"days": 3}).json()
            if kw_res.get("success"):
                kw_data = pd.DataFrame(kw_res["data"][:20])
                st.bar_chart(kw_data.set_index("keyword")["total_pv"], use_container_width=True, height=350)
        except Exception as e:
            st.error(f"키워드 데이터 로드 실패: {e}")

    # 섹션별 분석
    with col_right:
        st.subheader("📂 섹션별 분석")
        try:
            sec_res = requests.get(f"{API_BASE}/api/v1/dashboard/overview").json()
            sections = sec_res.get("sections", {})
            if sections.get("success"):
                sec_data = pd.DataFrame(sections["data"])
                st.bar_chart(sec_data.set_index("section_name")["total_pv"], use_container_width=True, height=350)
        except Exception as e:
            st.error(f"섹션 데이터 로드 실패: {e}")

    st.divider()

    # ── 기자별 랭킹 ──
    st.subheader("🏆 기자별 성과 랭킹")
    col_r1, col_r2 = st.columns([3, 1])
    with col_r2:
        days = st.selectbox("기간", [1, 7, 30], index=1, format_func=lambda x: {1: "오늘", 7: "이번 주", 30: "이번 달"}[x])

    try:
        rep_res = requests.get(f"{API_BASE}/api/v1/reporter/ranking", params={"days": days}).json()
        if rep_res.get("success"):
            rep_data = pd.DataFrame(rep_res["data"][:15])
            if not rep_data.empty:
                # 테이블
                display_df = rep_data[["reporter_name", "article_count", "total_pv", "avg_duration", "avg_pv_per_article"]].copy()
                display_df.columns = ["기자명", "기사 수", "총 PV", "평균 체류시간(초)", "기사당 PV"]
                display_df.index = range(1, len(display_df) + 1)
                display_df.index.name = "순위"
                st.dataframe(display_df, use_container_width=True, height=400)

                # 차트
                chart_df = rep_data.set_index("reporter_name")["total_pv"].sort_values(ascending=True)
                st.bar_chart(chart_df, use_container_width=True, horizontal=True, height=400)
    except Exception as e:
        st.error(f"기자 데이터 로드 실패: {e}")
