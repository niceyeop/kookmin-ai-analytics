from datetime import datetime, timedelta


class ReportService:
    """Mock 리포트 서비스"""

    async def generate_weekly_report(self) -> dict:
        period = f"{(datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')} ~ {datetime.now().strftime('%Y-%m-%d')}"
        return {
            "title": f"국민일보 주간 인사이트 리포트 ({period})",
            "report_type": "weekly",
            "content_markdown": f"""## 핵심 요약
- 이번 주 총 PV는 **약 150만**으로 전주 대비 **+5.2%** 상승했습니다.
- 가장 많이 읽힌 섹션은 **경제**(25만 PV), **사회**(22만 PV) 순입니다.
- 재방문율은 **28.5%**로 전주 대비 소폭 상승했습니다.

## 주요 지표
| 지표 | 이번 주 | 전주 | 증감 |
|------|---------|------|------|
| 총 PV | 1,502,340 | 1,428,100 | +5.2% |
| 순 방문자 | 623,450 | 598,200 | +4.2% |
| 평균 체류시간 | 67.3초 | 63.8초 | +5.5% |
| 재방문율 | 28.5% | 27.1% | +1.4%p |

## 트렌드 분석
- **경제** 섹션: 금리 관련 기사가 PV 급상승을 견인했습니다.
- **IT** 섹션: AI 관련 키워드가 트렌딩 상위를 차지했습니다.
- **스포츠** 섹션: 프로야구 개막으로 PV가 전주 대비 30% 상승했습니다.

## 전략 제안
1. 금리/경제 관련 후속 기사를 적극 배치하세요.
2. AI 트렌드 기획 기사를 준비하면 PV 상승이 기대됩니다.
3. 스포츠 섹션 콘텐츠를 메인에 적극 노출하세요.

## 주의 사항
- 주말 PV가 평일 대비 40% 하락하므로, 주말용 콘텐츠 전략이 필요합니다.
- 이탈률이 가장 높은 섹션은 **오피니언**(68%)이므로 제목 개선을 검토하세요.

---
*이 리포트는 테스트 모드에서 가상 데이터로 생성되었습니다.*
""",
            "generated_at": datetime.now().isoformat(),
        }

    async def generate_custom_report(self, template_prompt: str, variables: dict = None) -> dict:
        return {
            "title": f"커스텀 리포트 - {template_prompt[:50]}",
            "report_type": "custom",
            "content_markdown": f"""## 분석 결과

요청하신 **"{template_prompt[:80]}"** 에 대한 분석입니다.

### 데이터 요약
- 분석 기간 내 관련 데이터가 정상적으로 수집되었습니다.
- 핵심 지표는 전반적으로 양호한 수준입니다.

### 인사이트
1. 해당 주제의 독자 관심도가 최근 상승 추세입니다.
2. 관련 키워드의 검색량이 증가하고 있습니다.
3. 경쟁사 대비 콘텐츠 양은 부족하나 품질 지표는 우수합니다.

### 권장 사항
- 관련 주제의 심층 기사를 추가로 발행하세요.
- 독자 댓글과 공유 패턴을 모니터링하세요.

---
*이 리포트는 테스트 모드에서 가상 데이터로 생성되었습니다.*
""",
            "generated_at": datetime.now().isoformat(),
        }
