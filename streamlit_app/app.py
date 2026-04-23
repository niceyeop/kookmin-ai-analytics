import streamlit as st

st.set_page_config(
    page_title="국민일보 AI 분석툴",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 사이드바 네비게이션
st.sidebar.title("국민일보")
st.sidebar.caption("콘텐츠 데이터 AI 분석툴")
st.sidebar.divider()

page = st.sidebar.radio(
    "메뉴",
    ["📊 대시보드", "💬 AI 분석 챗", "📋 프롬프트 템플릿", "📑 인사이트 리포트"],
    label_visibility="collapsed",
)

if page == "📊 대시보드":
    from pages import dashboard
    dashboard.render()
elif page == "💬 AI 분석 챗":
    from pages import chat
    chat.render()
elif page == "📋 프롬프트 템플릿":
    from pages import templates
    templates.render()
elif page == "📑 인사이트 리포트":
    from pages import reports
    reports.render()
