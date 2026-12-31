"""Turn an agent-browser JSON batch into a reproducibly paced batch."""

import argparse
import json
import random
import sys


def pace(steps, seed, profile):
    rng = random.Random(seed)
    delay = {"fast": 90, "normal": 340, "deliberate": 720}[profile]
    actions = {
        "click",
        "dblclick",
        "press",
        "type",
        "fill",
        "scroll",
        "hover",
        "select",
        "check",
        "uncheck",
        "drag",
        "tap",
        "focus",
    }
    for step in steps:
        if (
            not isinstance(step, list)
            or not step
            or not all(isinstance(s, str) for s in step)
        ):
            raise ValueError("Expected arrays of command strings")
        if (
            step[0] in actions
            or step[:2] == ["keyboard", "type"]
            or (step[0] == "find" and actions.intersection(step[1:]))
        ):
            yield ["wait", str(round(delay * rng.uniform(0.82, 1.18)))]
        if step[0] == "click" and len(step) == 2 and profile != "fast":
            step = [*step, "--human"]
        yield step


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument(
        "--profile", choices=["fast", "normal", "deliberate"], default="normal"
    )
    args = p.parse_args()
    json.dump(list(pace(json.load(sys.stdin), args.seed, args.profile)), sys.stdout)
