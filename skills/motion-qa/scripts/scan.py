# /// script
# requires-python = ">=3.10"
# dependencies = ["av>=14", "numpy>=2", "pillow>=11"]
# ///
"""Index changed regions by presentation time. Render only requested evidence."""

import argparse
import itertools
import json
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw


def frames(path):
    with av.open(str(path)) as video:
        start = None
        for i, frame in enumerate(video.decode(video=0)):
            if frame.time is None:
                raise ValueError("Missing video timestamps")
            if start is None:
                start = frame.time
            yield i, round((frame.time - start) * 1000), frame


def scan(path, threshold, minimum):
    events = []
    last = 0
    prev = previous_delta = previous_changed = None
    for i, ms, frame in frames(path):
        w, h = frame.width, frame.height
        scale = min(1, 480 / max(w, h))
        small = frame.reformat(
            round(w * scale), round(h * scale), "rgb24", interpolation="AREA"
        )
        pixels = small.to_ndarray().astype(np.int16)
        if prev is not None:
            delta = pixels - prev
            changed = (np.abs(delta) >= threshold).any(axis=2)
            # A patch can flash and revert even while the rest of the UI moves.
            if events and events[-1]["last"] == i - 1:
                returned = (np.abs(delta + previous_delta) <= threshold // 2).all(
                    axis=2
                )
                score = int((returned & previous_changed & changed).sum())
                if score >= minimum:
                    events[-1]["reversals"].append([i - 1, score])
            previous_delta, previous_changed = delta, changed
            count = int(changed.sum())
            if count >= minimum:
                x = np.flatnonzero(changed.any(axis=0))
                y = np.flatnonzero(changed.any(axis=1))
                if (
                    not events
                    or ms - events[-1]["end"] > 100
                    or ms - events[-1]["start"] >= 750
                ):
                    events.append(
                        {
                            "start": last,
                            "end": ms,
                            "first": i - 1,
                            "peak": i,
                            "area": 0,
                            "box": [w, h, 0, 0],
                            "changes": 0,
                            "reversals": [],
                        }
                    )
                e = events[-1]
                e.update(end=ms, last=i, changes=e["changes"] + 1)
                if count > e["area"]:
                    e.update(area=count, peak=i)
                l, t, r, b = e["box"]
                e["box"] = [
                    min(l, max(0, int(x[0] / scale) - 24)),
                    min(t, max(0, int(y[0] / scale) - 24)),
                    max(r, min(w, int((x[-1] + 1) / scale) + 24)),
                    max(b, min(h, int((y[-1] + 1) / scale) + 24)),
                ]
        prev, last = pixels, ms
    if prev is None:
        raise ValueError("No decoded frames")
    return {"frames": i + 1, "last_ms": last, "size": [w, h], "events": events}


def select_frames(event, budget):
    first, last = event["first"], event["last"]
    indices = set(range(first, last + 1))
    if len(indices) > budget:
        peak = event["peak"]
        indices = {first, last, peak - 1, peak, min(last, peak + 1)}
        for index, _ in sorted(event["reversals"], key=lambda pair: -pair[1]):
            if len(indices) >= budget:
                break
            indices.add(index)
        while len(indices) < budget:
            ordered = sorted(indices)
            a, b = max(itertools.pairwise(ordered), key=lambda pair: pair[1] - pair[0])
            indices.add((a + b) // 2)
    return indices


def sheet(path, event, out, budget):
    indices = select_frames(event, budget)
    cols = min(4, len(indices))
    result = Image.new(
        "RGB", (cols * 300, ((len(indices) + cols - 1) // cols) * 210), "#16181c"
    )
    draw = ImageDraw.Draw(result)
    n = 0
    for i, ms, frame in frames(path):
        if i in indices:
            tile = frame.to_image().crop(event["box"])
            tile.thumbnail((296, 184))
            x, y = n % cols * 300, n // cols * 210
            result.paste(
                tile, (x + (300 - tile.width) // 2, y + (184 - tile.height) // 2)
            )
            draw.text((x + 5, y + 186), f"{ms} ms   #{i}", fill="white", font_size=16)
            n += 1
        if i >= event["last"]:
            break
    result.save(out)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--threshold", type=int, default=14, help="RGB channel delta")
    p.add_argument("--minimum", type=int, default=6, help="changed preview pixels")
    p.add_argument("--event", type=int, help="zero-based event to render")
    p.add_argument("--tiles", type=int, default=12)
    args = p.parse_args()
    if not 1 <= args.threshold <= 255 or args.minimum < 1 or not 5 <= args.tiles <= 64:
        p.error("threshold 1..255, minimum >=1, tiles 5..64")
    report = scan(args.video, args.threshold, args.minimum)
    events = report["events"]
    index = args.video.with_suffix(".motion.json")
    index.write_text(json.dumps(report, indent=2))
    print(f"{report['frames']} frames, {len(events)} events: {index}")
    for k, e in enumerate(events[:15]):
        print(
            f"{k}: {e['start']}..{e['end']} ms, {e['changes']} changes, {len(e['reversals'])} reversals, box {e['box']}"
        )
    if len(events) > 15:
        print(f"{len(events) - 15} more events in JSON")
    if args.event is not None:
        if not 0 <= args.event < len(events):
            p.error("event not found")
        out = args.video.with_suffix(f".motion-{args.event}.png")
        sheet(args.video, events[args.event], out, args.tiles)
        print(out)
