"""
카페 답글방식 프로그램 시작 속도 최적화 패치
기존 코드의 상단에 추가하여 import 속도를 개선합니다.
"""

# 🚀 시작 속도 최적화를 위한 지연 import 설정
import sys
import os

# 환경 변수 설정으로 불필요한 모듈 로딩 방지
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'  # .pyc 파일 생성 방지
os.environ['PYTHONOPTIMIZE'] = '2'           # 최적화 레벨 2

# 필수 모듈만 먼저 import
import time
import threading
import json
import tempfile
from datetime import datetime

# GUI 관련 모듈은 실제 사용 시점에 import하도록 지연 로딩
_pyside6_modules = {}
_selenium_modules = {}
_pandas_module = None
_requests_module = None

def lazy_import_pyside6():
    """PySide6 모듈들을 필요할 때만 import"""
    global _pyside6_modules
    if not _pyside6_modules:
        print("🔄 GUI 모듈 로딩 중...")
        from PySide6.QtWidgets import (
            QApplication, QMainWindow, QTabWidget, QWidget, QVBoxLayout, 
            QHBoxLayout, QGridLayout, QLabel, QLineEdit, QPushButton, 
            QTextEdit, QCheckBox, QProgressBar, QFileDialog, QMessageBox,
            QTableWidget, QTableWidgetItem, QHeaderView, QGroupBox,
            QSplitter, QFrame, QSpinBox, QComboBox, QListWidget, QDialog,
            QDialogButtonBox, QAbstractItemView, QMenu
        )
        from PySide6.QtCore import Qt, QThread, Signal, QObject, QTimer
        from PySide6.QtGui import QFont, QIcon, QPalette, QColor, QTextCursor, QScreen
        
        _pyside6_modules.update(locals())
        print("✅ GUI 모듈 로딩 완료")
    return _pyside6_modules

def lazy_import_selenium():
    """Selenium 모듈들을 필요할 때만 import"""
    global _selenium_modules
    if not _selenium_modules:
        print("🔄 브라우저 모듈 로딩 중...")
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.keys import Keys
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.common.action_chains import ActionChains
        
        _selenium_modules.update(locals())
        print("✅ 브라우저 모듈 로딩 완료")
    return _selenium_modules

def lazy_import_pandas():
    """pandas를 필요할 때만 import"""
    global _pandas_module
    if _pandas_module is None:
        print("🔄 데이터 처리 모듈 로딩 중...")
        import pandas as pd
        _pandas_module = pd
        print("✅ 데이터 처리 모듈 로딩 완료")
    return _pandas_module

def lazy_import_requests():
    """requests를 필요할 때만 import"""
    global _requests_module
    if _requests_module is None:
        print("🔄 네트워크 모듈 로딩 중...")
        import requests
        _requests_module = requests
        print("✅ 네트워크 모듈 로딩 완료")
    return _requests_module

# 시작 시간 측정
startup_time = time.time()
print(f"🚀 프로그램 시작: {datetime.now().strftime('%H:%M:%S')}")

def print_startup_time():
    """시작 시간 출력"""
    elapsed = time.time() - startup_time
    print(f"⏱️  총 시작 시간: {elapsed:.2f}초")

# 프로그램 시작 시 자동으로 시간 측정 시작
import atexit
atexit.register(print_startup_time)

# 사용 예시:
# 기존 코드에서 다음과 같이 변경
# from PySide6.QtWidgets import QApplication -> lazy_import_pyside6()['QApplication']
# import pandas as pd -> lazy_import_pandas()
# import requests -> lazy_import_requests()
