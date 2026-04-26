"""AI 분석 챗 페이지 (Standalone Mock 응답 버전)."""
import time

import plotly.express as px
import streamlit as st

from utils import mock_data


SAMPLE_PROMPTS = [
    "실시간 PV 현황을 알려줘",
    "이번 주 기자별 PV 랭킹을 보여줘",
    "섹션별 트렌드를 분석해줘",
    "트렌딩 키워드를 보여줘",
    "기사 발행 최적 시간대를 분석해줘",
    "메인에 띄울 기사를 추천해줘",
]


def _render_data_visual(item: dict):
    """AI 응답에 첨부된 데이터를 적절한 차트로 표현."""
    df = item.get("data")
    if df is None or df.empty:
        return
    t = item["type"]

    if t == "realtime_pv":
        fig = px.area(
            df, x="hour_bucket", y=["pageviews", "unique_users"],
            labels={"hour_bucket": "시간", "value": "수치", "variable": "지표"},
        )
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=20, b=0))
        st.plotly_chart(fig, use_container_width=True)

    elif t == "reporter":
        fig = px.bar(
            df.sort_values("total_pv"), x="total_pv", y="reporter_name",
            orientation="h", color="total_pv", color_continuous_scale="Viridis",
            labels={"total_pv": "총 PV", "reporter_name": "기자"},
        )
        fig.update_layout(height=350, margin=dict(l=0, r=0, t=20, b=0),
                          coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    elif t == "section":
        fig = px.pie(df, names="section_name", values="total_pv", hole=0.4)
        fig.update_layout(height=350, margin=dict(l=0, r=0, t=20, b=0))
        st.plotly_chart(fig, use_container_width=True)

    elif t == "keyword":
        fig = px.bar(
            df.sort_values("total_pv"), x="total_pv", y="keyword",
            orientation="h", color="total_pv", color_continuous_scale="Reds",
            labels={"total_pv": "PV", "keyword": "키워드"},
        )
        fig.update_layout(height=350, margin=dict(l=0, r=0, t=20, b=0),
                          coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    elif t == "publish_time":
        fig = px.line(
            df, x="hour", y="avg_pv", markers=True,
            labels={"hour": "발행 시각(시)", "avg_pv": "평균 PV"},
        )
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=20, b=0))
        st.plotly_chart(fig, use_container_width=True)

    elif t == "recommend":
        st.dataframe(
            df.rename(columns={
                "rank": "순위", "title": "제목", "section": "섹션",
                "reporter": "기자", "pv": "PV", "duration": "체류시간(초)",
                "published_at": "발행시각",
            }),
            use_container_width=True, hide_index=True, height=350,
        )


def render():
    st.title("💬 AI 분석 챗")
    st.caption("자연어로 데이터에 대해 질문하세요. (Mock AI 응답)")

    # 세션 상태 초기화
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {"role": "assistant", "content": "안녕하세요! 콘텐츠 데이터에 대해 무엇이든 물어보세요. 👋", "data": None, "type": None}
        ]

    # ── 빠른 질문 버튼 ──
    st.markdown("##### 🚀 빠른 질문")
    cols = st.columns(3)
    for i, p in enumerate(SAMPLE_PROMPTS):
        with cols[i % 3]:
            if st.button(p, key=f"sp_{i}", use_container_width=True):
                st.session_state._pending_prompt = p

    st.divider()

    # ── 대화 히스토리 표시 ──
    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("data") is not None:
                _render_data_visual({"type": msg.get("type"), "data": msg["data"]})

    # ── 입력 처리 ──
    pending = st.session_state.pop("_pending_prompt", None)
    user_prompt = st.chat_input("예: 이번 주 PV가 가장 높은 기사를 알려줘") or pending

    if user_prompt:
        # 사용자 메시지
        st.session_state.chat_messages.append(
            {"role": "user", "content": user_prompt, "data": None, "type": None}
        )
        with st.chat_message("user"):
            st.markdown(user_prompt)

        # AI 응답
        with st.chat_message("assistant"):
            with st.spinner("분석 중..."):
                time.sleep(0.6)  # 분석 시뮬레이션
                response = mock_data.simulate_ai_response(user_prompt)
            st.markdown(response["answer"])
            _render_data_visual(response)

        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": response["answer"],
            "data": response.get("data"),
            "type": response.get("type"),
        })

    # ── 사이드 옵션 ──
    with st.sidebar:
        st.divider()
        if st.button("🗑️ 대화 초기화", use_container_width=True):
            st.session_state.chat_messages = [
                {"role": "assistant", "content": "대화가 초기화되었습니다. 새로 시작해보세요!", "data": None, "type": None}
            ]
            st.rerun()
