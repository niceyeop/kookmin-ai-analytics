"""
Mock 모드 활성화 스크립트
실행: python enable_mock.py
원복: python enable_mock.py --restore
"""
import shutil
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

SWAP_MAP = {
    "app/services/bigquery_service.py": "app/services/mock_bigquery_service.py",
    "app/services/ai_chat_service.py": "app/services/mock_ai_chat_service.py",
    "app/services/analytics_service.py": "app/services/mock_analytics_service.py",
    "app/services/report_service.py": "app/services/mock_report_service.py",
}

if "--restore" in sys.argv:
    print("\n🔄 원본 서비스로 복원합니다...\n")
    for original, mock in SWAP_MAP.items():
        backup = original + ".real"
        if os.path.exists(backup):
            shutil.copy2(backup, original)
            os.remove(backup)
            print(f"  ✅ {original} 복원 완료")
        else:
            print(f"  ⚠️  {backup} 백업 파일 없음 (이미 원본 상태)")
    print("\n✅ 원본 모드로 전환 완료!")
else:
    print("\n🧪 Mock 테스트 모드를 활성화합니다...\n")
    for original, mock in SWAP_MAP.items():
        if not os.path.exists(mock):
            print(f"  ❌ {mock} 파일이 없습니다!")
            continue
        backup = original + ".real"
        if not os.path.exists(backup):
            shutil.copy2(original, backup)
            print(f"  📦 {original} → {backup} 백업")
        shutil.copy2(mock, original)
        print(f"  ✅ {mock} → {original} 적용")
    print("\n✅ Mock 모드 활성화 완료!")
    print("\n이제 서버를 시작하세요:")
    print("  cd backend")
    print("  pip install -r requirements.txt")
    print("  uvicorn app.main:app --reload --port 8000")
    print("\nAPI 문서: http://localhost:8000/docs")
