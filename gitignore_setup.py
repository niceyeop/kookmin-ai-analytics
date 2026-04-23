import os

content = """# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
*.egg
.venv/
venv/
env/

# 환경 설정 (API 키 포함 - 절대 올리지 마세요)
.env
*.real

# 데이터베이스
*.db
*.sqlite3

# GCP 인증 키
credentials/
*.json
!package.json

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Node
node_modules/
frontend/node_modules/
frontend/build/

# Streamlit
streamlit_app/.streamlit/

# 기타
*.log
*.tmp
"""

filepath = os.path.join("kookmin-ai-analytics", ".gitignore")
# 현재 폴더가 이미 프로젝트 안이면
if os.path.exists("backend"):
    filepath = ".gitignore"

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)

print(f"✅ .gitignore 생성 완료: {filepath}")
