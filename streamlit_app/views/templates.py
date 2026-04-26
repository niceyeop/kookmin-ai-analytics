"""프롬프트 템플릿 관리 페이지."""
import streamlit as st


DEFAULT_TEMPLATES = [
    {
        "name": "주간 트래픽 요약",
        "category": "정기 리포트",
        "prompt": "이번 주 전체 PV/UV 추이와 전주 대비 증감, 상위 5개 섹션 변화를 요약해줘.",
    },
    {
        "name": "기자별 성과 분석",
        "category": "정기 리포트",
        "prompt": "이번 주 기자별 PV 랭킹과 기사당 평균 PV가 가장 높은 기자 TOP 5를 알려줘.",
    },
    {
        "name": "트렌딩 키워드 모니터링",
        "category": "실시간 모니터링",
        "prompt": "최근 24시간 트렌딩 키워드 TOP 10과 관련 기사 수를 알려줘.",
    },
    {
        "name": "메인 기사 추천",
        "category": "편집 의사결정",
        "prompt": "지금 메인에 노출하면 좋을 기사를 트래픽·체류시간 종합 점수로 추천해줘.",
    },
    {
        "name": "발행 시간대 최적화",
        "category": "편집 의사결정",
        "prompt": "지난 30일 데이터를 기반으로 기사 발행 최적 시간대를 분석해줘.",
    },
    {
        "name": "독자 여정 분석",
        "category": "심화 분석",
        "prompt": "최근 30일간 독자 여정(유입 → 체류 → 이탈) 패턴과 개선 포인트를 알려줘.",
    },
]


def render():
    st.title("📋 프롬프트 템플릿")
    st.caption("자주 쓰는 분석 요청을 템플릿으로 저장하고 한 번에 실행하세요.")

    if "templates" not in st.session_state:
        st.session_state.templates = list(DEFAULT_TEMPLATES)

    # ── 새 템플릿 추가 ──
    with st.expander("➕ 새 템플릿 추가", expanded=False):
        with st.form("add_template_form", clear_on_submit=True):
            c1, c2 = st.columns([2, 1])
            with c1:
                name = st.text_input("템플릿 이름", placeholder="예: 일간 인기 기사 정리")
            with c2:
                category = st.selectbox(
                    "카테고리",
                    ["정기 리포트", "실시간 모니터링", "편집 의사결정", "심화 분석", "기타"],
                )
            prompt = st.text_area(
                "프롬프트 내용", placeholder="예: 오늘 PV 상위 10개 기사를 표로 정리해줘.",
                height=100,
            )
            submitted = st.form_submit_button("저장", type="primary")
            if submitted:
                if name and prompt:
                    st.session_state.templates.append({
                        "name": name, "category": category, "prompt": prompt,
                    })
                    st.success(f"템플릿 '{name}' 저장 완료!")
                    st.rerun()
                else:
                    st.error("이름과 프롬프트는 필수입니다.")

    st.divider()

    # ── 카테고리 필터 ──
    categories = sorted({t["category"] for t in st.session_state.templates})
    selected_cat = st.multiselect("카테고리 필터", categories, default=categories)
    filtered = [t for t in st.session_state.templates if t["category"] in selected_cat]

    if not filtered:
        st.info("조건에 해당하는 템플릿이 없습니다.")
        return

    # ── 템플릿 카드 ──
    for i, t in enumerate(filtered):
        with st.container(border=True):
            c1, c2, c3 = st.columns([5, 2, 1])
            with c1:
                st.markdown(f"### {t['name']}")
                st.caption(f"🏷️ {t['category']}")
                st.markdown(f"> {t['prompt']}")
            with c2:
                if st.button("▶️ 실행", key=f"run_{i}", use_container_width=True, type="primary"):
                    st.session_state._pending_prompt = t["prompt"]
                    st.session_state._jump_to_chat = True
                    st.toast(f"AI 챗으로 이동해 '{t['name']}'을(를) 실행합니다.")
            with c3:
                if t in DEFAULT_TEMPLATES:
                    st.caption("🔒 기본")
                else:
                    if st.button("🗑️", key=f"del_{i}", use_container_width=True, help="삭제"):
                        st.session_state.templates.remove(t)
                        st.rerun()

    if st.session_state.get("_jump_to_chat"):
        st.session_state._jump_to_chat = False
        st.info("👈 사이드바의 'AI 분석 챗' 메뉴를 클릭하면 선택한 프롬프트가 실행됩니다.")
