import streamlit as st
import requests

API_BASE = "http://localhost:8000"

DEFAULT_TEMPLATES = [
    {"name": "내 기사 성과 리포트", "category": "article_report",
     "prompt": "{reporter_name} 기자의 최근 {days}일 기사 성과를 분석해줘.",
     "vars": {"reporter_name": "김민수", "days": "7"}},
    {"name": "섹션별 트렌드", "category": "section_trend",
     "prompt": "최근 {days}일간 섹션별 트렌드를 분석해줘.",
     "vars": {"days": "7"}},
    {"name": "독자 여정 분석", "category": "reader_journey",
     "prompt": "최근 {days}일간 독자 여정을 분석해줘.",
     "vars": {"days": "30"}},
    {"name": "경쟁 기사 비교", "category": "competitive",
     "prompt": "'{keyword}' 관련 기사들의 성과를 비교해줘.",
     "vars": {"keyword": "AI"}},
    {"name": "최적 발행 시간", "category": "article_report",
     "prompt": "최근 {days}일 데이터로 최적 발행 시간을 분석해줘.",
     "vars": {"days": "30"}},
]


def render():
    st.title("📋 프롬프트 템플릿")
    st.caption("자주 사용하는 분석 요청을 템플릿으로 저장하고 빠르게 실행하세요.")

    tab_use, tab_manage = st.tabs(["📌 템플릿 사용", "⚙️ 템플릿 관리"])

    with tab_use:
        st.markdown("#### 템플릿 선택 후 변수를 입력하고 실행하세요")

        for i, tmpl in enumerate(DEFAULT_TEMPLATES):
            with st.expander(f"**{tmpl['name']}** ({tmpl['category']})", expanded=False):
                st.code(tmpl["prompt"], language=None)

                # 변수 입력
                filled_vars = {}
                if tmpl["vars"]:
                    cols = st.columns(len(tmpl["vars"]))
                    for j, (var_name, default_val) in enumerate(tmpl["vars"].items()):
                        with cols[j]:
                            filled_vars[var_name] = st.text_input(
                                var_name, value=default_val, key=f"var_{i}_{var_name}"
                            )

                # 실행 버튼
                if st.button(f"🚀 실행", key=f"run_{i}", use_container_width=True):
                    prompt = tmpl["prompt"]
                    for var_name, var_val in filled_vars.items():
                        prompt = prompt.replace(f"{{{var_name}}}", var_val)

                    st.info(f"📝 실행 중: {prompt}")

                    try:
                        response = requests.post(
                            f"{API_BASE}/api/v1/chat/",
                            json={"message": prompt, "user_id": "template_user",
                                  "user_name": "테스트 기자", "user_department": "편집국"},
                            timeout=30,
                        )
                        data = response.json()
                        st.markdown("---")
                        st.markdown("### 📊 분석 결과")
                        st.markdown(data.get("answer", "응답 없음"))
                    except Exception as e:
                        st.error(f"오류: {e}")

    with tab_manage:
        st.markdown("#### 새 템플릿 등록")

        with st.form("new_template"):
            name = st.text_input("템플릿 이름")
            category = st.selectbox("카테고리",
                ["article_report", "section_trend", "reader_journey", "competitive"])
            prompt_text = st.text_area("프롬프트 (변수는 {변수명} 형태로 입력)",
                placeholder="예: {reporter_name} 기자의 최근 {days}일 기사 성과를 분석해줘.")
            submitted = st.form_submit_button("등록", use_container_width=True)

            if submitted and name and prompt_text:
                st.success(f"✅ '{name}' 템플릿이 등록되었습니다. (Mock 모드)")

        st.markdown("---")
        st.markdown("#### 등록된 템플릿 목록")
        for tmpl in DEFAULT_TEMPLATES:
            st.markdown(f"- **{tmpl['name']}** `{tmpl['category']}` — {tmpl['prompt'][:60]}...")
