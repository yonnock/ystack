# /// script
# requires-python = ">=3.10"
# dependencies = ["av>=14", "numpy>=2", "pillow>=11"]
# ///
"""Run with uv run tests/motion_qa.py."""

import sys
import tempfile
from pathlib import Path

import av
import numpy as np
from PIL import Image

sys.dont_write_bytecode = True
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "skills/motion-qa/scripts")
)
from pace import pace
from scan import scan, select_frames, sheet

steps = [["wait", "button"], ["click", "button"], ["press", "Escape"]]
normal = list(pace(steps, 42, "normal"))
assert normal == list(pace(steps, 42, "normal"))
assert normal != list(pace(steps, 43, "normal"))
assert normal[2][-1] == "--human" and list(pace(steps, 42, "fast"))[2] == steps[1]

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "motion.mkv"
    with av.open(str(path), "w") as video:
        stream = video.add_stream("ffv1", rate=60)
        stream.width, stream.height = 960, 540
        stream.pix_fmt = "yuv420p"
        for i in range(120):
            frame = np.zeros((540, 960, 3), dtype=np.uint8)
            if i == 30:  # A single 16.7 ms flash between long static holds.
                frame[100:112, 200:212] = 255
            if i in (65, 73):
                frame[350:362, 100:112] = 255
            if i >= 60:
                x = min(i, 78) * 5
                frame[30:90, x : x + 40] = 255
            video.mux(stream.encode(av.VideoFrame.from_ndarray(frame, format="rgb24")))
        video.mux(stream.encode())
    flash, move = scan(path, 14, 6)["events"]
    assert (flash["first"], flash["last"]) == (29, 31)
    assert flash["box"][0] <= 200 and flash["box"][2] >= 212
    assert (move["first"], move["last"]) == (59, 78)
    assert {65, 73} <= select_frames(move, 12)
    assert [i for i, score in move["reversals"]] == [60, 65, 73]
    sheet(path, move, path.with_suffix(".png"), 12)
    with Image.open(path.with_suffix(".png")) as image:
        assert image.size == (1200, 630)
