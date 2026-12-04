# -*- mode: python ; coding: utf-8 -*-
# TODO: add config.json to datas, or copy it next to the exe in a build script, so the packaged game ships with its settings instead of falling back to the defaults.
# TODO: add an icon file and a Windows version info file to the EXE.
# TODO: try a one-file build (onefile) so the game can be shared as a single exe.
# TODO: add a build script or a GitHub Actions workflow that runs the tests and builds the exe for each release.


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='GuessingEngine',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='GuessingEngine',
)
