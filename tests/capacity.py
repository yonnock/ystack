# /// script
# requires-python = ">=3.10"
# dependencies = ["psutil>=7,<8"]
# ///
"""Run with uv run tests/capacity.py. No T3 server or network required."""

import psutil
import runpy
import subprocess
from pathlib import Path
from unittest.mock import patch

probe = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "skills/capacity/scripts/ystack")
)
remote = probe["remote"]
link = dict(label="untrusted label", environmentId="one", status="reachable")
config = {"one": "worker"}
sample = probe["local"]()
assert 0 <= sample["cpuUsedPercent"] <= 100
assert 0 < sample["memoryAvailableGb"] <= sample["memoryTotalGb"]

with patch.dict(remote.__globals__, read_json=lambda *args: [sample]):
    result = remote(link, config)
    assert result["label"] == link["label"]
    assert result["diskFreeGb"] == sample["diskFreeGb"]

with patch("subprocess.check_output") as run:
    for status in ("expired", "unreachable"):
        assert remote(dict(link, status=status), config)["status"] == status
    for aliases in ({}, {"one": "-option"}, {"one": "two words"}):
        assert "status" in remote(link, aliases)
    run.assert_not_called()
    run.side_effect = subprocess.TimeoutExpired("ssh", 10)
    assert "status" in remote(link, config)
    assert run.call_args.args[0][-2:] == (
        "worker",
        "~/.local/bin/ystack capacity --local --json",
    )
    run.side_effect = None
    run.return_value = b"not json"
    assert "status" in remote(link, config)
    run.return_value = b'[{"cpuUsedPercent": null}]'
    assert "status" in remote(link, config)
    run.return_value = b"{}"
    rows = probe["snapshot"]()
    assert rows[0]["label"] == sample["label"] and "status" in rows[1]

with (
    patch("psutil.cpu_times", return_value=psutil.cpu_times()),
    patch("time.sleep"),
):
    assert "status" in probe["local"]()

with patch.dict(
    remote.__globals__, read_json=lambda *args: [{}, dict(link, status="expired")]
):
    rows = probe["snapshot"]()
    assert rows[1]["status"] == "invalid link metadata"
    assert rows[2]["status"] == "expired"
