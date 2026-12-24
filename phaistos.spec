# INGENIUM  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. No copying, adaptation, redistribution, reverse
# engineering or commercial use without the author's written permission.
# See LICENCE.txt. Every distributed copy carries a build marker.
# -*- mode: python ; coding: utf-8 -*-
#
# Phaistos — standalone macOS app.
#
#   Built by "Build Mac App.command". You do not run this file yourself.
#
# Uses only PyInstaller arguments that exist in both 5 and 6: PyInstaller 6.0
# removed `cipher`, `win_no_prefer_redirects`, `win_private_assemblies` and the
# zipped_data/zipfiles arguments, and `pip install pyinstaller` installs 6.

import json
import os
import re
import sys

from PyInstaller.utils.hooks import collect_all

# R65: who the app is comes from app.json (Phaistos's builder writes a new one
# for each new app): the name under the icon, the bundle id, the file names.
try:
    with open(os.path.join(SPECPATH, 'app.json'), encoding='utf-8') as _fh:
        _cfg = json.load(_fh)
except Exception:
    _cfg = {}
APP_NAME = re.sub(r'\s+', ' ', re.sub(r'[^A-Za-z0-9 ._-]', '', str(_cfg.get('name') or ''))).strip() or 'Phaistos'
APP_FILE = re.sub(r'[^A-Za-z0-9._-]', '', str(_cfg.get('file_name') or '')) or 'Phaistos'
APP_ID = str(_cfg.get('app_id') or 'com.yannieforest.phaistos')
if not re.match(r'^[A-Za-z][A-Za-z0-9]*(\.[A-Za-z][A-Za-z0-9]*)+$', APP_ID):
    raise SystemExit('app.json: app_id %r is not a valid id (letters and digits, dots between)' % APP_ID)
APP_VERSION = os.environ.get('INGENIUM_VERSION', '3.72')
# 8.34: the page in this repository keeps the apps it carries in files beside it (carried-*.txt), so it has room to grow. The app
# carries the page whole, as every build before 8.34 did: tools/carried.py puts each file back in its place, each checked first by its
# length and fingerprint, into build/ingenium-whole/phaistos.html, and that page is the one packed; this folder's own page is left as it
# is. A page that names no such file is packed as it is.
def _whole_page():
    with open(os.path.join(SPECPATH, 'phaistos.html'), encoding='utf-8', newline='') as _fh:
        _pg = _fh.read()
    if ' data-side="' not in _pg:
        return 'phaistos.html'
    _tool = os.path.join(SPECPATH, 'tools', 'carried.py')
    if not os.path.isfile(_tool):
        raise SystemExit('phaistos.html keeps files beside it, and tools/carried.py, which puts them back, is not here')
    import importlib.util
    _sp = importlib.util.spec_from_file_location('ingenium_carried', _tool)
    _c = importlib.util.module_from_spec(_sp)
    _sp.loader.exec_module(_c)
    if not _c.names(_pg):
        return 'phaistos.html'
    _w = _c.whole(_pg, SPECPATH)
    _d = os.path.join(SPECPATH, 'build', 'ingenium-whole')
    os.makedirs(_d, exist_ok=True)
    with open(os.path.join(_d, 'phaistos.html'), 'w', encoding='utf-8', newline='') as _fh:
        _fh.write(_w)
    print('phaistos.html made whole again from the %d files beside it: %d bytes' % (len(_c.names(_pg)), len(_w.encode('utf-8'))))
    return os.path.join(_d, 'phaistos.html')
_own = [(_whole_page(), '.')]
# R75: the seal is the icon when it is there; a build without it still
# finishes, with the plain icon
for _f in ('phaistos.icns', 'phaistos.png'):
    if os.path.isfile(os.path.join(SPECPATH, _f)):
        _own.append((_f, '.'))
ICON = 'phaistos.icns' if os.path.isfile(os.path.join(SPECPATH, 'phaistos.icns')) else None
for _f in ('app.json', 'THIRD_PARTY_NOTICES.txt', 'LICENCE.txt', 'TERMS.txt', 'PRIVACY.txt'):   # 7.37: the terms and the privacy notice
    if os.path.isfile(os.path.join(SPECPATH, _f)):
        _own.append((_f, '.'))
# 7.37: the licences THIRD_PARTY_NOTICES.txt points to travel beside it
if os.path.isdir(os.path.join(SPECPATH, 'licences')):
    _own.append(('licences', 'licences'))

# 6.57: the speech models dictation writes with (modules/r254.js), beside the page, when the build fetched them (build-mac.yml)
if os.path.isdir(os.path.join(SPECPATH, 'speech')):
    _own.append(('speech', 'speech'))
# 6.59: the folder search (rag/*.js and rag/vendor/), beside the page, when the build fetched its files (build-mac.yml): the page's
# loader (modules/r202.js) imports ./rag/main.js from the app's own address, and the chat answers from her folders (modules/r257.js)
if os.path.isfile(os.path.join(SPECPATH, 'rag', 'main.js')) and os.path.isdir(os.path.join(SPECPATH, 'rag', 'vendor')):
    _own.append(('rag', 'rag'))

extra_datas = []
extra_binaries = []
extra_hidden = []

# pywebview loads its own JavaScript from disk while a window opens, so those
# files must travel inside the bundle. collect_all takes a package's modules,
# data and binaries together, and a package that is absent is simply skipped.
# certifi travels too: its cacert.pem is a DATA file (hidden imports alone do
# not bring it), and the relay verifies https calls against it.
# 7.37: cryptography (app_seal_737.py) seals what passes between her devices; its compiled part (_rust, with OpenSSL) travels whole
for _pkg in ('webview', 'proxy_tools', 'objc', 'Foundation', 'WebKit', 'certifi', 'cryptography'):
    try:
        _d, _b, _h = collect_all(_pkg)
        extra_datas += _d
        extra_binaries += _b
        extra_hidden += _h
    except Exception as _e:
        print('ingenium: nothing collected for %s (%s)' % (_pkg, _e))

a = Analysis(
    ['phaistos_app.py'],
    pathex=[],
    binaries=extra_binaries,
    # the app itself travels inside the bundle
    datas=extra_datas + _own,
    # Named outright because PyInstaller cannot see them: pywebview chooses its
    # backend while running, so nothing in the source imports these by name.
    # Left out, the app builds cleanly and then cannot draw a window. Any that
    # are not installed are merely reported, which does not stop the build.
    hiddenimports=[
        'webview.platforms.cocoa',
        # 6.83: Fabrica brings everything from GitHub with git's own protocol (dulwich, a git written in Python; app_hub_683.py)
        'dulwich', 'dulwich.client', 'dulwich.repo', 'dulwich.objects', 'dulwich.pack', 'dulwich.protocol', 'urllib3',
        # 6.86: Fabrica reads every repository on this computer from the drive (app_disk_686.py)
        'dulwich.object_store', 'dulwich.index',
        # 7.37 (app_seal_737.py): sealed between her devices
        'cryptography', 'cryptography.hazmat.primitives.asymmetric.ec', 'cryptography.hazmat.primitives.ciphers.aead',
        'cryptography.hazmat.primitives.kdf.hkdf', 'cryptography.hazmat.primitives.serialization', 'cryptography.hazmat.primitives.hashes',
        'objc',
        'Foundation',
        'AppKit',
        'WebKit',
        # R53/R57: the relay and the loopback server need this whole chain.
        # R57 also imports them statically at the top of phaistos_app.py, but
        # naming them here is belt and braces: with noarchive=True these land
        # as loose files on sys.path, where any import finds them.
        'urllib.request',
        'urllib.error',
        'urllib.parse',
        'http.client',
        'http.server',
        'socketserver',
        'ssl',
        '_ssl',
        'certifi',
        'email',
        'email.message',
        'email.parser',
        'email.feedparser',
        'email.header',
        'email.charset',
        'email.utils',
        'quopri',
        'uu',
        'mimetypes',
        'socket',
        'selectors',
        'tempfile',
        'json',
        'pathlib',
        'datetime',
        'shutil',
        'subprocess',
        'threading',
        'functools',
        'base64',
        'hmac',
        'hashlib',
    ] + extra_hidden,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=True,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=APP_FILE,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=True,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=ICON,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name=APP_FILE,
)

if sys.platform == 'darwin':
    app = BUNDLE(
        coll,
        name=APP_FILE + '.app',
        icon=ICON,
        bundle_identifier=APP_ID,
        info_plist={
            'CFBundleName': APP_NAME,
            'CFBundleDisplayName': APP_NAME,
            'CFBundleShortVersionString': APP_VERSION,
            'CFBundleVersion': APP_VERSION,
            'NSHighResolutionCapable': True,
            'LSMinimumSystemVersion': '11.0',
            # R74: the one permission Phaistos can ask for. macOS 15 asks before
            # an app reaches other devices on the home network; this is what it
            # shows. Phaistos does so only to use, or lend, models between the
            # person's own computers, and only after they set that up. It never
            # asks for the microphone, the camera, or anything else.
            # 6.56 (8 November 2026): the one exception is the microphone, for dictation in the message box, which Phaistos
            # writes down on this Mac with Scriba's speech models (modules/r254.js); macOS asks her once, with these words.
            'NSLocalNetworkUsageDescription': 'Phaistos uses the home network only to lend models to your other devices, or to use the models of your other computer, when you set that up in Settings.',
            # 7.95: App Nap left out. macOS slows an app whose window is out of sight (its timers, its network); a Mac mini lending
            # its models with Phaistos's window behind another, or a MacBook reading with the Mac mini's model, must not be slowed.
            # (The app also holds an NSProcessInfo activity while it lends or works: desktop/app_awake_795.py.)
            'NSAppSleepDisabled': True,
            'NSMicrophoneUsageDescription': 'Phaistos listens only while you press the microphone key in the message box, to write down what you say here on this Mac. The sound never leaves it.',
        },
    )
