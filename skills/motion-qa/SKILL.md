---
name: motion-qa
description: Record and inspect real UI workflows for flashes, jumps, awkward transitions, slow feedback and interactions that break under fast input. Use for motion QA, human-paced browser demos, or frame-by-frame review of an existing screen recording.
---

# Motion QA

Keep **evidence** separate from **presentation**. A nice cursor, a trimmed pause or
a rendered mock cannot prove the app responded well. For an existing video, start
at Scan. For a demo alone, use the cursor and skip diagnostics unless needed.

## Capture

Use a disposable session and fictional data. Define a visible postcondition for
each action, including dismissal, recovery and a second attempt. Dry-run on a
resettable fixture. Keep recording, traces and frames local unless sharing is
authorized. Do not replay real submissions.

With agent-browser (tested on 0.45.1), open the target in your own named session,
set the viewport, stage the initial state and put the steps in a JSON batch.
Use stable selectors across re-renders. Example for a toggle:

```json
[["wait","button"],["click","button"],["wait","[aria-expanded=true]"],["click","button"],["wait","[aria-expanded=false]"],["wait","500"]]
```

From the skill folder, with SESSION, FLOW and a fresh absolute OUT directory set:

```sh
python3 scripts/pace.py --profile normal --seed 42 < "$FLOW" > "$OUT/steps.json" &&
agent-browser --session "$SESSION" record start "$OUT/raw.mp4" --fps 60 &&
(
  trap 'agent-browser --session "$SESSION" record stop' EXIT
  agent-browser --session "$SESSION" batch --bail < "$OUT/steps.json"
)
```

- The seed varies **pauses** by ±18%, not browser scheduling. Plain clicks use
  the browser's eased approach. For explicit paths use `mouse move X Y --human
  --duration 350 --seed 42` and verify the target before pressing.
- Reset and run `fast` (short pauses, no added glide) for interruption bugs.
  Wait for input readiness, not animation completion. Confirm the second action
  actually landed mid-transition; use event timestamps if it matters. Use
  `deliberate` for reading time. Check keyboard and reduced motion where relevant.
- For a separate demonstration add `--cursor` to record start. Leave it off
  for analysis: pointer motion can hide small changes. Preserve raw timing.
  Close only sessions you created, including on failure.

## Scan

```sh
uv run scripts/scan.py "$OUT/raw.mp4"
uv run scripts/scan.py "$OUT/raw.mp4" --event 1 --tiles 12
```

Read the text index first. Times are milliseconds from the first decoded frame;
boxes are left/top/right/bottom in encoded pixels. The adjacent JSON lists all
events. Inspect only relevant PNGs, not entire recordings. Start with short
flashes, unexpected motion after settling, and the transition around each
reported problem. The sheet includes the preceding frame, peak change and
neighbors, and the end. Reversals flag patches that change and return in consecutive frames, not
necessarily bugs. The sheet prioritizes the largest ones. For flashes during
motion, inspect the reversal list and use `--tiles 48` at 60 fps; a sparse
sheet can miss a flash. For
exact detail extract the original decoded frame by its sheet number:

```sh
ffmpeg -v error -i "$OUT/raw.mp4" -vf 'select=eq(n\,17)' -frames:v 1 "$OUT/detail.png"
```

The scanner compares every decoded frame at up to 480 px on the long side;
changes separated by over 100 ms split, continuous motion splits about every
750 ms. These are inspection windows, not semantic animations. Small or
low-contrast effects can disappear: try `--threshold 6 --minimum 2` or crop
the original first. Compression, clocks and carets can cause false positives.
A missing event is not evidence that an action worked.

## Diagnose and verify

- Distinguish input delay, late first feedback, uneven motion, wrong final state
  and capture artifacts. Check real-time playback for feel. Never infer GPU
  usage or dropped display frames from a recording's nominal FPS.
- For suspect intervals, repeat without video using browser tracing or native
  frame metrics. Correlate input, long tasks and paint. Inspect CSS/Web Animations
  with `document.getAnimations()`; it misses canvas and some script-driven motion.
  Isolate one cause at a time, such as a persistent overlay or idle animation.
- When fixes are in scope, change the app, not the recording. Repeat on the same
  data, viewport, build mode, profile and seed; then vary the seed. Compare action
  to outcome, not absolute video offsets. Report trigger, timestamp, observed
  effect, evidence, and anything not reproduced. Keep a regression assertion
  about behavior rather than exact frame counts.
