@echo off
chcp 65001 > nul
echo 🚀 GitHub huntingsoul 저장소에 푸시 시작...
echo.

REM Git 저장소 초기화
echo 📁 Git 저장소 초기화 중...
git init

REM 원격 저장소 연결
echo 🔗 원격 저장소 연결 중...
git remote add origin https://github.com/hyunryoung/huntingsoul.git

REM .gitignore 파일 생성
echo 📝 .gitignore 파일 생성 중...
echo *.pyc > .gitignore
echo __pycache__/ >> .gitignore
echo *.pyo >> .gitignore
echo *.pyd >> .gitignore
echo .Python >> .gitignore
echo env/ >> .gitignore
echo venv/ >> .gitignore
echo .venv/ >> .gitignore
echo *.log >> .gitignore
echo *.key >> .gitignore
echo work_progress.json >> .gitignore
echo app_config.json >> .gitignore
echo cafe_posting_log_*.txt >> .gitignore
echo dist/ >> .gitignore
echo build/ >> .gitignore

REM 파일 추가
echo ➕ 파일 추가 중...
git add .

REM 커밋
echo 💾 커밋 생성 중...
git commit -m "🎉 카페 답글방식 자동화 프로그램 v1.0.0

✅ 주요 기능:
- 답글 자동 작성 및 댓글 순차 작성
- 멤버공개 → 전체공개 자동 변경
- 라이선스 인증 시스템
- 자동 업데이트 기능
- 멀티스레드 지원 (1-5개)
- 프록시 서버 지원
- 댓글 차단 기능
- 머신 ID 복사 기능

🔧 기술 스택:
- Python 3.11+
- PySide6 (GUI)
- Selenium (웹 자동화)
- 멀티스레딩
- 프록시 로테이션"

REM 메인 브랜치로 푸시
echo 🚀 GitHub에 푸시 중...
git branch -M main
git push -u origin main

REM 첫 번째 릴리즈 태그 생성
echo 🏷️ v1.0.0 태그 생성 중...
git tag v1.0.0
git push origin v1.0.0

echo.
echo ✅ GitHub 푸시 완료!
echo 📁 저장소: https://github.com/hyunryoung/huntingsoul
echo 🏷️ 릴리즈: v1.0.0
echo.
pause
