"""국민일보 콘텐츠 데이터 AI 분석툴 — Standalone Streamlit 앱 진입점.

백엔드 API가 없어도 동작하도록 Mock 데이터를 내장하고 있습니다.
실행: `streamlit run app.py`
"""
import streamlit as st

st.set_page_config(
    page_title="국민일보 AI 분석툴",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── 사이드바 ───────────────────────────────────────────
with st.sidebar:
    st.title("📰 국민일보")
    st.caption("콘텐츠 데이터 AI 분석툴")
    st.divider()

    page = st.radio(
        "메뉴",
        ["📊 대시보드", "💬 AI 분석 챗", "📋 프롬프트 템플릿", "📑 인사이트 리포트"],
        label_visibility="collapsed",
    )

    st.divider()
    with st.expander("ℹ️ 앱 정보", expanded=False):
        st.markdown(
            """
            - **버전**: Standalone v1.0
            - **모드**: Mock 데이터 (백엔드 불필요)
            - **데이터**: 시드 기반 자동 생성
            - **새로고침**: 매일 자정
            """
        )

    st.caption("© 2026 국민일보 디지털 미디어")


# ── 라우팅 ─────────────────────────────────────────────
if page == "📊 대시보드":
    from views import dashboard
    dashboard.render()
elif page == "💬 AI 분석 챗":
    from views import chat
    chat.render()
elif page == "📋 프롬프트 템플릿":
    from views import templates
    templates.render()
elif page == "📑 인사이트 리포트":
    from views import reports
    reports.render()
