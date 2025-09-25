# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['카페 답글방식 9.25.py'],
    pathex=[],
    binaries=[],
    datas=[('license_manager_modern.py', '.')],
    hiddenimports=['PySide6', 'PySide6.QtCore', 'PySide6.QtWidgets', 'PySide6.QtGui', 'selenium', 'pandas', 'openpyxl', 'webdriver_manager', 'PIL', 'requests', 'psutil', 'pyperclip', 'tkinter', 'tkinter.messagebox'],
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
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
