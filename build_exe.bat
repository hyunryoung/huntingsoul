@echo off
chcp 65001
title 카페 답글방식 EXE 빌드

echo 🔧 카페 답글방식 EXE 빌드를 시작합니다...
echo.

echo 📦 필요한 패키지 설치 중...
pip install -r requirements.txt
echo.

echo 🏗️ PyInstaller로 EXE 빌드 중...
pyinstaller ^
    --onefile ^
    --noconsole ^
    --name="카페_답글방식_v1.0.0" ^
    --exclude-module=PyQt5 ^
    --exclude-module=PyQt6 ^
    --exclude-module=PySide6.Qt3DAnimation ^
    --exclude-module=PySide6.Qt3DCore ^
    --exclude-module=PySide6.Qt3DExtras ^
    --exclude-module=PySide6.Qt3DInput ^
    --exclude-module=PySide6.Qt3DLogic ^
    --exclude-module=PySide6.Qt3DRender ^
    --exclude-module=PySide6.QtCharts ^
    --exclude-module=PySide6.QtDataVisualization ^
    --exclude-module=PySide6.QtMultimedia ^
    --exclude-module=PySide6.QtMultimediaWidgets ^
    --exclude-module=PySide6.QtWebEngine ^
    --exclude-module=PySide6.QtWebEngineCore ^
    --exclude-module=PySide6.QtWebEngineWidgets ^
    --exclude-module=PySide6.QtPdf ^
    --exclude-module=PySide6.QtPdfWidgets ^
    --exclude-module=matplotlib ^
    --exclude-module=scipy ^
    --exclude-module=IPython ^
    --exclude-module=jupyter ^
    --add-data="*.json;." ^
    --add-data="*.key;." ^
    --hidden-import=PySide6.QtCore ^
    --hidden-import=PySide6.QtGui ^
    --hidden-import=PySide6.QtWidgets ^
    --hidden-import=selenium ^
    --hidden-import=webdriver_manager ^
    --hidden-import=win32clipboard ^
    --hidden-import=win32con ^
    --hidden-import=PIL ^
    --hidden-import=pandas ^
    --hidden-import=openpyxl ^
    --hidden-import=psutil ^
    --hidden-import=pyperclip ^
    --hidden-import=requests ^
    --collect-submodules=selenium.webdriver ^
    --collect-submodules=webdriver_manager ^
    "카페 답글방식 9.25.py"

echo.
if exist "dist\카페_답글방식_v1.0.0.exe" (
    echo ✅ EXE 빌드가 완료되었습니다!
    echo 📁 파일 위치: dist\카페_답글방식_v1.0.0.exe
    echo.
    echo 📂 dist 폴더를 열겠습니다...
    explorer dist
) else (
    echo ❌ EXE 빌드에 실패했습니다.
    echo 오류 로그를 확인해주세요.
)

pause
