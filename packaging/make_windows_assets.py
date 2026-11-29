"""Make the Windows / Microsoft Store images from the app logo (super8/resources/super8.png):

    packaging/super8.ico                    Windows program icon (16-256 px, PNG-compressed entries)
    packaging/msix/Assets/*.png             MSIX tile images the package manifest refers to
    packaging/store/logos/*.png             optional Store listing art (tile icon, box art, poster)

Run from the repository root after changing the logo:  python packaging/make_windows_assets.py
"""
import os
import struct
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PyQt6.QtCore import QBuffer, QIODevice, QRectF, Qt  # noqa: E402
from PyQt6.QtGui import QColor, QFont, QGuiApplication, QImage, QLinearGradient, QPainter, QPainterPath  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "super8" / "resources" / "super8.png"
BG_TOP, BG_BOTTOM = QColor("#1c1c1e"), QColor("#050505")  # matches the logo's dark backdrop


def scaled(img: QImage, size: int) -> QImage:
    return img.scaled(size, size, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)


def png_bytes(img: QImage) -> bytes:
    buf = QBuffer()
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    img.save(buf, "PNG")
    return bytes(buf.data())


def write_ico(img: QImage, path: Path, sizes=(16, 20, 24, 32, 40, 48, 64, 96, 128, 256)) -> None:
    """An .ico holding one PNG per size (Windows Vista and later read PNG entries)."""
    blobs = [(s, png_bytes(scaled(img, s))) for s in sizes]
    header = struct.pack("<HHH", 0, 1, len(blobs))
    offset = 6 + 16 * len(blobs)
    entries, data = b"", b""
    for s, blob in blobs:
        entries += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(blob), offset + len(data))
        data += blob
    path.write_bytes(header + entries + data)


def canvas(w: int, h: int) -> tuple[QImage, QPainter]:
    img = QImage(w, h, QImage.Format.Format_ARGB32)
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
    g = QLinearGradient(0, 0, 0, h)
    g.setColorAt(0, BG_TOP)
    g.setColorAt(1, BG_BOTTOM)
    p.fillRect(0, 0, w, h, g)
    return img, p


def logo_on(w: int, h: int, logo: QImage, logo_size: int, cy: float | None = None, tagline: str = "") -> QImage:
    img, p = canvas(w, h)
    lg = scaled(logo, logo_size)
    top = (h - logo_size) / 2 if cy is None else cy - logo_size / 2
    target = QRectF((w - logo_size) / 2, top, logo_size, logo_size)
    # the logo is a round emblem on a black square: show just the emblem on the art's backdrop
    clip = QPainterPath()
    r = logo_size * 0.468
    clip.addEllipse(target.center(), r, r)
    p.save()
    p.setClipPath(clip)
    p.drawImage(target, lg)
    p.restore()
    if tagline:
        f = QFont("Sans")
        f.setStyleHint(QFont.StyleHint.SansSerif)
        f.setPixelSize(int(w * 0.045))
        p.setFont(f)
        p.setPen(QColor("#d8c3a5"))
        p.drawText(QRectF(0, top + logo_size + h * 0.03, w, h * 0.1), int(Qt.AlignmentFlag.AlignHCenter), tagline)
    p.end()
    return img


def main() -> int:
    app = QGuiApplication(sys.argv)  # fonts and image scaling need a GUI application
    app.setApplicationName("Super8")
    logo = QImage(str(LOGO))
    if logo.isNull():
        sys.exit(f"cannot read {LOGO}")
    write_ico(logo, ROOT / "packaging" / "super8.ico")
    assets = ROOT / "packaging" / "msix" / "Assets"
    scaled(logo, 150).save(str(assets / "Square150x150Logo.png"))
    scaled(logo, 44).save(str(assets / "Square44x44Logo.png"))
    scaled(logo, 50).save(str(assets / "StoreLogo.png"))
    logo_on(310, 150, logo, 140).save(str(assets / "Wide310x150Logo.png"))
    logos = ROOT / "packaging" / "store" / "logos"
    scaled(logo, 300).save(str(logos / "tile-icon-300.png"))
    logo_on(2160, 2160, logo, 1500).save(str(logos / "box-art-2160.png"))
    logo_on(1440, 2160, logo, 1100, cy=920, tagline="Free video editing for everyone").save(str(logos / "poster-art-1440x2160.png"))
    for f in sorted([ROOT / "packaging" / "super8.ico", *assets.iterdir(), *logos.iterdir()]):
        print(f"wrote {f.relative_to(ROOT)} ({f.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
