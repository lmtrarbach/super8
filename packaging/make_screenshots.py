"""Render Microsoft Store screenshots (1920x1080) of the real app into packaging/store/screenshots/.

    python packaging/make_screenshots.py

Uses generated test clips (tools/make_samples.py); screenshots made with real footage look better.
"""
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = ROOT / "packaging" / "store" / "screenshots"

from PyQt6.QtWidgets import QApplication  # noqa: E402

from super8.ui.main_window import MainWindow, apply_dark_theme  # noqa: E402


def main() -> int:
    samples = Path(tempfile.mkdtemp(prefix="super8-samples-"))
    subprocess.run([sys.executable, str(ROOT / "tools" / "make_samples.py"), str(samples)], check=True)
    app = QApplication(["Super8"])
    apply_dark_theme(app)
    w = MainWindow()
    w.resize(1920, 1080)
    w.show()

    def pump(sec):
        end = time.time() + sec
        while time.time() < end:
            app.processEvents()
            time.sleep(0.01)

    w.import_files([str(samples / n) for n in ("talk.mp4", "clip_a.mp4", "clip_b.mp4", "logo.png")])
    pump(4)
    ids = {m.name: m.id for m in w.project.media.values()}
    p = w.project
    w.place_media(ids["talk.mp4"], 0, None)
    w.place_media(ids["clip_a.mp4"], 30, None)
    w.place_media(ids["clip_b.mp4"], 36, None)
    p.video_tracks[0].clips[1].tin = "dissolve"
    w.add_title(1.0, preset="lower_box", focus_text=False)
    w.add_title(31.0, preset="chapter", focus_text=False)
    c = w.timeline.canvas
    c.markers = [(6.6, 8.0), (16.3, 17.7)]
    c.set_track_height(p.audio_tracks[0], 90)
    c.zoom_fit()
    OUT.mkdir(parents=True, exist_ok=True)

    # 1 editing: timeline, titles, silence marks
    w.left_tabs.setCurrentWidget(w.bin)
    w.set_playhead(3.0)
    pump(1)
    w.grab().save(str(OUT / "1-timeline.png"))

    # 2 transform: rotated, stretched logo with handles and guides
    w.place_media(ids["logo.png"], 2.0, p.video_tracks[2])
    logo = p.video_tracks[2].clips[0]
    logo.scale, logo.rotation, logo.pos_x, logo.pos_y = 0.4, -14.0, 220, -90
    w.monitor.guides = {"safe", "thirds"}
    c.selection = {logo.id}
    w.set_playhead(4.0)
    w.changed()
    w._refresh_inspector()
    pump(1)
    w.grab().save(str(OUT / "2-transform.png"))

    # 3 graphics templates
    w.monitor.guides = set()
    w.left_tabs.setCurrentWidget(w.graphics)
    c.selection = {p.video_tracks[1].clips[0].id}
    w._refresh_inspector()
    w.set_playhead(2.0)
    pump(1)
    w.grab().save(str(OUT / "3-graphics.png"))

    # 4 AI assistant (an illustrative exchange)
    w.left_tabs.setCurrentWidget(w.bin)
    w.show_ai()
    w.ai.suggest_row.setVisible(False)
    w.ai.entries = [
        {"role": "user", "text": "Cut the long pauses and add a lower third for Jane Doe"},
        {"role": "tool", "text": "Read the project", "status": "ok"},
        {"role": "tool", "text": "Looked at frames", "status": "ok"},
        {"role": "tool", "text": "Found silences", "status": "ok"},
        {"role": "tool", "text": "Cut ranges", "status": "ok"},
        {"role": "tool", "text": "Added a title", "status": "ok"},
        {"role": "assistant", "text": "Done. I removed **7 long pauses** (13.3 s), so the talk now runs 16.7 s, "
                                      "and added a lower third for **Jane Doe** at 0:01. Press **Ctrl+Z** to undo "
                                      "it all."},
    ]
    w.ai.refresh_account()
    w.ai.account.setText("signed in")
    w.ai._render()
    pump(1)
    w.grab().save(str(OUT / "4-ai-assistant.png"))
    for f in sorted(OUT.glob("*.png")):
        print("wrote", f.relative_to(ROOT))
    w.modified = False
    w.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
