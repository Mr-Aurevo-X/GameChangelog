# -*- mode: python ; coding: utf-8 -*-
# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
import json

from PyInstaller.utils.win32.versioninfo import (
    FixedFileInfo, StringFileInfo, StringStruct, StringTable,
    VarFileInfo, VarStruct, VSVersionInfo,
)

VERSION = json.load(open('version.json', encoding='utf-8'))['version']
_nums = tuple(int(n) for n in VERSION.split('.')) + (0,)
VERSION_INFO = VSVersionInfo(
    ffi=FixedFileInfo(filevers=_nums, prodvers=_nums),
    kids=[
        StringFileInfo([StringTable('040904B0', [
            StringStruct('CompanyName', 'Mr-Aurevo-X'),
            StringStruct('FileDescription', 'GameChangelog'),
            StringStruct('FileVersion', VERSION),
            StringStruct('InternalName', 'GameChangelog'),
            StringStruct('LegalCopyright', 'Copyright (C) 2026 Mr-Aurevo-X. GPL-3.0-or-later.'),
            StringStruct('OriginalFilename', 'GameChangelog.exe'),
            StringStruct('ProductName', 'GameChangelog'),
            StringStruct('ProductVersion', VERSION),
            StringStruct('Comments', 'https://github.com/Mr-Aurevo-X/GameChangelog'),
        ])]),
        VarFileInfo([VarStruct('Translation', [0x0409, 1200])]),
    ],
)

a = Analysis(
    ['host\\host.py'],
    pathex=[],
    binaries=[],
    datas=[('ui', 'ui'), ('version.json', '.'), ('host/crypto_donations.json', '.')],
    hiddenimports=['release_notice', 'about_support', 'donations', 'origin'],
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
    a.binaries,
    a.datas,
    [],
    name='GameChangelog',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['ui\\brand-icon.ico'],
    version=VERSION_INFO,
)
