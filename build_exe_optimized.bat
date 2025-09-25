@echo off
chcp 65001
title 카페 답글방식 EXE 빌드 (최적화 버전)

echo 🔧 카페 답글방식 EXE 빌드를 시작합니다... (최적화 모드)
echo.

echo 📦 필요한 패키지 설치 중...
pip install -r requirements.txt
echo.

echo 🏗️ PyInstaller로 EXE 빌드 중... (속도 최적화)
pyinstaller ^
    --onefile ^
    --noconsole ^
    --optimize=2 ^
    --strip ^
    --name="카페_답글방식_v1.0.0_fast" ^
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
    --exclude-module=PySide6.QtBluetooth ^
    --exclude-module=PySide6.QtLocation ^
    --exclude-module=PySide6.QtNfc ^
    --exclude-module=PySide6.QtRemoteObjects ^
    --exclude-module=PySide6.QtSensors ^
    --exclude-module=PySide6.QtSerialBus ^
    --exclude-module=PySide6.QtSerialPort ^
    --exclude-module=PySide6.QtTextToSpeech ^
    --exclude-module=matplotlib ^
    --exclude-module=scipy ^
    --exclude-module=IPython ^
    --exclude-module=jupyter ^
    --exclude-module=notebook ^
    --exclude-module=numba ^
    --exclude-module=llvmlite ^
    --exclude-module=test ^
    --exclude-module=tests ^
    --exclude-module=unittest ^
    --exclude-module=doctest ^
    --exclude-module=pdb ^
    --exclude-module=pydoc ^
    --add-data="*.json;." ^
    --add-data="license.key;." ^
    --hidden-import=PySide6.QtCore ^
    --hidden-import=PySide6.QtGui ^
    --hidden-import=PySide6.QtWidgets ^
    --hidden-import=selenium.webdriver.chrome.service ^
    --hidden-import=selenium.webdriver.common.by ^
    --hidden-import=selenium.webdriver.support.ui ^
    --hidden-import=selenium.webdriver.support.expected_conditions ^
    --hidden-import=webdriver_manager.chrome ^
    --hidden-import=win32clipboard ^
    --hidden-import=win32con ^
    --hidden-import=PIL.Image ^
    --hidden-import=pandas.core ^
    --hidden-import=openpyxl.workbook ^
    --hidden-import=psutil ^
    --hidden-import=pyperclip ^
    --hidden-import=requests ^
    "카페 답글방식 9.25.py"

echo.
if exist "dist\카페_답글방식_v1.0.0_fast.exe" (
    echo ✅ 최적화된 EXE 빌드가 완료되었습니다!
    echo 📁 파일 위치: dist\카페_답글방식_v1.0.0_fast.exe
    echo.
    echo 📊 파일 크기 비교:
    if exist "dist\카페_답글방식_v1.0.0.exe" (
        dir dist\카페_답글방식_v1.0.0.exe | find "카페_답글방식_v1.0.0.exe"
    )
    dir dist\카페_답글방식_v1.0.0_fast.exe | find "카페_답글방식_v1.0.0_fast.exe"
    echo.
    echo 📂 dist 폴더를 열겠습니다...
    explorer dist
) else (
    echo ❌ EXE 빌드에 실패했습니다.
    echo 오류 로그를 확인해주세요.
)

pause
