# PyInstaller recipe: builds Super8 as a Windows folder with Super8.exe (used for the Microsoft Store).
#   pyinstaller packaging/super8.spec --noconfirm        ->  dist/Super8/Super8.exe
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

ROOT = Path(SPECPATH).parent
sys.path.insert(0, str(ROOT))

# Qt modules Super8 never uses; leaving them out keeps the download smaller.
# (QtMultimedia stays: it plays the preview audio.)
EXCLUDES = [
    "PyQt6.QtWebEngineCore", "PyQt6.QtWebEngineWidgets", "PyQt6.QtWebEngineQuick", "PyQt6.QtQml",
    "PyQt6.QtQuick", "PyQt6.QtQuickWidgets", "PyQt6.Qt3DCore", "PyQt6.QtCharts", "PyQt6.QtDataVisualization",
    "PyQt6.QtBluetooth", "PyQt6.QtPositioning", "PyQt6.QtSql", "PyQt6.QtDesigner", "PyQt6.QtHelp",
    "tkinter", "pytest", "stripe", "setuptools",
]

a = Analysis(
    [str(ROOT / "packaging" / "launch.py")],
    pathex=[str(ROOT)],
    datas=[(str(ROOT / "super8" / "resources"), "super8/resources")] + collect_data_files("anthropic"),
    hiddenimports=collect_submodules("av") + ["anthropic", "numpy"],
    excludes=EXCLUDES,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name="Super8",
    console=False,
    icon=str(ROOT / "packaging" / "super8.ico"),
)
coll = COLLECT(exe, a.binaries, a.datas, name="Super8")
