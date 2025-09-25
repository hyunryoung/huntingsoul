"""
PyInstaller 빌드 스크립트
카페 답글방식 자동화 프로그램을 onefile EXE로 빌드
"""

import os
import sys
import subprocess
import shutil
from datetime import datetime

def create_spec_file():
    """PyInstaller spec 파일 생성"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['카페 답글방식 9.25.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[
        'PySide6', 'PySide6.QtCore', 'PySide6.QtWidgets', 'PySide6.QtGui',
        'selenium', 'pandas', 'openpyxl', 'webdriver_manager', 
        'PIL', 'requests', 'psutil', 'pyperclip', 'customtkinter',
        'tkinter', 'tkinter.messagebox', 'tkinter.filedialog',
        'encodings.utf_8', 'encodings.cp949', 'encodings.ascii'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['matplotlib', 'scipy', 'numpy'],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='CafeReplyAutomation',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,  # UPX 비활성화 (DLL 로딩 문제 방지)
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
'''
    
    with open('CafeReplyAutomation.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("📄 PyInstaller spec 파일 생성 완료")

def build_exe():
    """EXE 파일 빌드"""
    print("🏗️ EXE 파일 빌드 시작...")
    
    # spec 파일 생성
    create_spec_file()
    
    # 이전 빌드 정리
    if os.path.exists("dist"):
        print("🗑️ 이전 빌드 폴더 정리 중...")
        shutil.rmtree("dist")
    
    if os.path.exists("build"):
        shutil.rmtree("build")
    
    # PyInstaller 실행
    cmd = [
        "python", "-m", "PyInstaller", 
        "CafeReplyAutomation.spec", 
        "--clean", "--noconfirm"
    ]
    
    print("⚙️ PyInstaller 실행 중...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print("✅ 빌드 성공!")
        
        # 빌드된 파일 확인
        exe_path = "dist/CafeReplyAutomation.exe"
        if os.path.exists(exe_path):
            file_size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
            print(f"📁 실행 파일: {exe_path}")
            print(f"📏 파일 크기: {file_size:.1f} MB")
            
            # 릴리즈용 파일명으로 복사
            release_filename = f"CafeReplyAutomation_v{get_version()}.exe"
            release_path = f"dist/{release_filename}"
            shutil.copy2(exe_path, release_path)
            print(f"📦 릴리즈 파일: {release_path}")
            
            return release_path
        else:
            print("❌ 실행 파일을 찾을 수 없습니다")
            return None
    else:
        print("❌ 빌드 실패!")
        print(f"오류: {result.stderr}")
        return None

def get_version():
    """버전 정보 추출"""
    try:
        with open('카페 답글방식 9.25.py', 'r', encoding='utf-8') as f:
            content = f.read()
            
        import re
        version_match = re.search(r'__version__ = ["\']([^"\']+)["\']', content)
        if version_match:
            return version_match.group(1)
        else:
            return "1.0.0"
    except:
        return "1.0.0"

def main():
    """메인 함수"""
    print("🏗️ 카페 답글방식 자동화 프로그램 빌드 도구")
    print("=" * 50)
    
    # 빌드 실행
    exe_file = build_exe()
    
    if exe_file:
        print("\n🎯 빌드 완료!")
        print("📋 다음 단계:")
        print("1. dist 폴더의 실행 파일 테스트")
        print("2. GitHub Release에 EXE 파일 업로드")
        print("3. 사용자에게 배포")
        print(f"\n📁 릴리즈 파일: {exe_file}")
    else:
        print("\n❌ 빌드 실패!")

if __name__ == "__main__":
    main()
