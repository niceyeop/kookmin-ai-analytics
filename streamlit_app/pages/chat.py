import streamlit as st
import requests

API_BASE = "http://localhost:8000"

QUICK_PROMPTS = [
    ("📊 실시간 PV", "실시간 PV 현황을 알려줘"),
    ("🏆 기자 랭킹", "이번 주 기자별 PV 랭킹을 보여줘"),
    ("📈 섹션 트렌드", "섹션별 트렌드를 분석해줘"),
    ("🔥 트렌딩 키워드", "트렌딩 키워드를 보여줘"),
    ("🧭 독자 여정", "최근 30일간 독자 여정을 분석해줘"),
    ("⏰ 발행 시간", "기사 발행 최적 시간대를 분석해줘"),
    ("🏠 메인 추천", "메인에 띄울 기사를 추천해줘"),
]


def render():
    st.title("💬 AI 데이터 분석 챗")
    st.caption("자연어로 데이터를 분석하세요. 질문을 입력하면 AI가 데이터를 조회하고 인사이트를 제공합니다.")

    # 세션 상태 초기화
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    # 빠른 질문 버튼
    if not st.session_state.chat_messages:
        st.markdown("#### 무엇을 분석할까요?")
        cols = st.columns(4)
        for i, (label, prompt) in enumerate(QUICK_PROMPTS):
            col = cols[i % 4]
            if col.button(label, key=f"quick_{i}", use_container_width=True):
                _send_message(prompt)
                st.rerun()

    # 대화 이력 표시
    for msg in st.session_state.chat_messages:
        with st.chat_message(msg["role"], avatar="👤" if msg["role"] == "user" else "🤖"):
            st.markdown(msg["content"])

    # 입력
    if prompt := st.chat_input("분석하고 싶은 내용을 입력하세요..."):
        _send_message(prompt)
        st.rerun()

    # 사이드바에 대화 초기화 버튼
    if st.session_state.chat_messages:
        if st.sidebar.button("🗑️ 대화 초기화", use_container_width=True):
            st.session_state.chat_messages = []
            st.rerun()


def _send_message(user_message: str):
    # 사용자 메시지 추가
    st.session_state.chat_messages.append({"role": "user", "content": user_message})

    # API 호출
    try:
        response = requests.post(
            f"{API_BASE}/api/v1/chat/",
            json={
                "message": user_message,
                "user_id": "streamlit_user",
                "user_name": "테스트 기자",
                "user_department": "편집국",
            },
            timeout=30,
        )
        data = response.json()
        answer = data.get("answer", "응답을 받지 못했습니다.")

        # 도구 호출 정보 표시
        tool_calls = data.get("tool_calls", [])
        if tool_calls:
            tools_used = ", ".join([tc.get("function", tc.get("intent", "")) for tc in tool_calls])
            answer = f"*📡 데이터 조회: {tools_used}*\n\n{answer}"

    except Exception as e:
        answer = f"⚠️ API 연결 오류: {e}"

    st.session_state.chat_messages.append({"role": "assistant", "content": answer})
