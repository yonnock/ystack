---
name: motion-qa
description: >-
  Use when a UI change affects motion, timing or user interaction, such as how
  the UI responds to taps, swipes or typing, or how a sheet, dialog, toast or
  loading state appears or closes. Also use to review an existing screen
  recording or make a demo or prototype video. Check for flashes, jumps, delayed
  feedback and interactions that break under fast input. Skip static edits.
---

# Motion QA

Keep **evidence** separate from **presentation**. A nice cursor, a trimmed pause or
a rendered mock cannot prove the app responded well. For an existing video, start
at Scan. For a demo alone, use the cursor and skip diagnostics unless needed.

## What good looks like

Pick the interaction where a screenshot is most likely to hide a problem.
Follow it through completion, cancellation or retry as appropriate.

- The first visible response acknowledges the input. About 100 ms is a useful
  target for feedback, not a deadline for the whole operation.
- Motion explains what changed. Related elements move together, targets stay
  under the pointer and loading states don't flash between settled states.
- The next action works as soon as it is safe. Reversing direction continues
  from the current position. Removing unnecessary motion is a valid fix.

## Capture

Use a disposable session and fictional data. Define a visible postcondition for
each action, including dismissal, recovery and a second attempt. Dry-run on a
resettable fixture. Keep recording, traces and frames local unless sharing is
authorized. Do not replay real submissions.

For native apps, use the platform recorder and pass the resulting video to Scan.
For the web, `pace.py` prepares the batch; it does not operate the browser.
With agent-browser (tested on 0.45.1), open the target in your own named session,
set the viewport, stage the initial state and put the steps in a JSON batch.
Use stable selectors across re-renders. Example for a toggle:

```json
[["wait","button"],["click","button"],["wait","[aria-expanded=true]"],["click","button"],["wait","[aria-expanded=false]"],["wait","500"]]
```

From the skill folder, set SESSION to your session name, FLOW to the JSON file
and OUT to a fresh absolute directory for each run. Reset the fixture between runs.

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
- Start with `normal`. Use `deliberate` for reading time or delayed changes.
  For interruptible transitions, also try `fast` (short pauses, no added glide).
  Reverse a toggle, dismiss a panel while it opens or navigate away during
  loading. Choose the most relevant case, not every combination.
- Wait for input readiness, not animation completion. Compare the second input
  timestamp with the transition start and end or cancellation. If it missed,
  shorten the gap or report interruption as unverified. A fast run alone
  does not prove overlap.
- For dialogs and menus, open by keyboard, dismiss with Escape and check where
  focus returns. On touch, try a second tap, a cancelled swipe or opening
  the on-screen keyboard as applicable.
- For motion changes, repeat with reduced motion. In a separate light-mode
  browser session use `agent-browser --session "$SESSION" set media light reduced-motion`.
  Verify the preference took effect and the outcome remains clear without
  unnecessary movement.
- For a separate demonstration add `--cursor` to record start. Leave it off
  for analysis: pointer motion can hide small changes. Preserve raw timing.
  Close only sessions you created, including on failure.

## Present

A video made to show someone looks like the **real device**.

- **Built feature:** record it in the app on a simulator, emulator or device.
- **Prototype:** place it at real size in the manufacturer's official frame,
  with the status bar. Leave the frame unchanged and follow its license. If no
  official frame exists, show only the screen; never draw a device yourself.
- Say next to the video whether it is a recording or a prototype.

## Scan

From the skill folder, index first. For an existing recording, substitute its
path and work on a local copy. Pick a zero-based event from the index before
running the second command (example: event 0).

```sh
uv run scripts/scan.py "$OUT/raw.mp4"
uv run scripts/scan.py "$OUT/raw.mp4" --event 0 --tiles 12
```

The adjacent JSON lists all events. Times are milliseconds from the first
decoded frame; boxes are left/top/right/bottom in encoded pixels.

**An event is a time window, not a transition.** Several clicks can share one
event, and one transition can span several. Inspect only relevant windows.
Start with up to 12 tiles per event. The sheet includes the preceding frame,
peak change and neighbors, and the end. Reversals mark pixels that change
and immediately return, not necessarily bugs. For suspected flashes, check
the reversal list and use `--tiles 48` at 60 fps. Sparse sheets can miss them.
For detail, extract the original frame by its sheet number:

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

## Done when

Verify the expected outcome, including recovery and any interruption you
tested. Account for unexpected motion and report untested cases explicitly.
For fixes, keep short before/after evidence of the same interaction.
