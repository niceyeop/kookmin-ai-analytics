import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def render():
    st.title("📑 인사이트 리포트")
    st.caption("AI가 데이터를 종합 분석하여 자동으로 인사이트 리포트를 생성합니다.")

    tab_weekly, tab_custom = st.tabs(["📅 주간 리포트", "✏️ 커스텀 리포트"])

    # ── 주간 리포트 ──
    with tab_weekly:
        st.markdown("#### 주간 인사이트 리포트 자동 생성")
        st.markdown("지난 7일간의 PV, 섹션, 기자 성과, 키워드 데이터를 종합 분석합니다.")

        if st.button("📊 주간 리포트 생성", use_container_width=True, type="primary"):
            with st.spinner("AI가 데이터를 분석하고 리포트를 작성하고 있습니다..."):
                try:
                    response = requests.get(f"{API_BASE}/api/v1/reports/weekly", timeout=60)
                    data = response.json()

                    st.markdown("---")
                    st.markdown(f"## {data.get('title', '주간 리포트')}")
                    st.caption(f"생성 시각: {data.get('generated_at', '')}")
                    st.markdown("---")
                    st.markdown(data.get("content_markdown", "리포트 내용이 없습니다."))

                    # 다운로드 버튼
                    report_text = data.get("content_markdown", "")
                    st.download_button(
                        "📥 마크다운 다운로드",
                        data=report_text,
                        file_name="weekly_report.md",
                        mime="text/markdown",
                        use_container_width=True,
                    )
                except Exception as e:
                    st.error(f"리포트 생성 실패: {e}")

    # ── 커스텀 리포트 ──
    with tab_custom:
        st.markdown("#### 커스텀 분석 리포트")
        st.markdown("원하는 분석 주제를 입력하면 AI가 맞춤형 리포트를 생성합니다.")

        prompt = st.text_area(
            "분석 요청",
            placeholder="예: 이번 달 경제 섹션의 PV 추이와 인기 기사 특성을 분석하고, 다음 달 콘텐츠 전략을 제안해줘.",
            height=120,
        )

        if st.button("📝 커스텀 리포트 생성", use_container_width=True, disabled=not prompt):
            with st.spinner("AI가 분석 중입니다..."):
                try:
                    response = requests.post(
                        f"{API_BASE}/api/v1/reports/custom",
                        json={"template_prompt": prompt},
                        timeout=60,
                    )
                    data = response.json()

                    st.markdown("---")
                    st.markdown(f"## {data.get('title', '커스텀 리포트')}")
                    st.caption(f"생성 시각: {data.get('generated_at', '')}")
                    st.markdown("---")
                    st.markdown(data.get("content_markdown", "리포트 내용이 없습니다."))

                    report_text = data.get("content_markdown", "")
                    st.download_button(
                        "📥 마크다운 다운로드",
                        data=report_text,
                        file_name="custom_report.md",
                        mime="text/markdown",
                        use_container_width=True,
                    )
                except Exception as e:
                    st.error(f"리포트 생성 실패: {e}")

    # ── 사이드바 안내 ──
    st.sidebar.markdown("---")
    st.sidebar.markdown("#### 💡 리포트 팁")
    st.sidebar.markdown(
        "- 주간 리포트는 **매주 월요일** 자동 발행을 권장합니다\n"
        "- 커스텀 리포트로 **특정 섹션, 기자, 기간**을 지정할 수 있습니다\n"
        "- 생성된 리포트는 마크다운으로 다운로드 가능합니다"
    )
