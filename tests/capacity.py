# /// script
# requires-python = ">=3.10"
# dependencies = ["psutil>=7,<8"]
# ///
"""Run with uv run tests/capacity.py. No T3 server or network required."""

import json
import os
import runpy
import subprocess
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

import psutil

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

with (
    patch.dict(remote.__globals__, cache_dir=lambda: None),
    patch("subprocess.check_output") as run,
):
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
    patch("psutil.cpu_times", return_value=psutil.cpu_times(percpu=True)),
    patch("time.sleep"),
):
    assert "status" in probe["local"]()

with patch.dict(
    remote.__globals__,
    cache_dir=lambda: None,
    read_json=lambda *args: [{}, dict(link, status="expired")],
):
    rows = probe["snapshot"]()
    assert rows[1]["status"] == "invalid link metadata"
    assert rows[2]["status"] == "expired"

with (
    tempfile.TemporaryDirectory() as tmp,
    patch.dict(os.environ, XDG_CACHE_HOME=tmp, XDG_CONFIG_HOME=tmp),
    patch("subprocess.check_output") as run,
):
    cache = probe["cache_dir"]()
    assert cache and cache.is_dir()
    discover = probe["discover"]
    run.return_value = json.dumps([dict(link, urls=["private"], cpuUsedPercent=99)])
    assert discover(cache, False) == [link]
    (path,) = cache.glob("links-*.json")
    assert json.loads(path.read_text()) == [link]
    assert discover(cache, False) == [link] and run.call_count == 1
    run.return_value = "[]"
    assert discover(cache, True) == [] and run.call_count == 2
    recent = time.time() - 14 * 60
    os.utime(path, (recent, recent))
    assert discover(cache, False) == [] and run.call_count == 2
    old = time.time() - 15 * 60 - 1
    os.utime(path, (old, old))
    run.return_value = json.dumps([link])
    assert discover(cache, False) == [link] and run.call_count == 3
    path.write_text("{")
    assert discover(cache, False) == [link] and run.call_count == 4
    with patch.dict(os.environ, T3CODE_HOME=tmp):
        assert discover(cache, False) == [link] and run.call_count == 5
    (cache / "ssh.json").write_text(json.dumps(config))
    run.side_effect = [json.dumps([dict(sample, cpuUsedPercent=n)]) for n in (10, 80)]
    assert [probe["snapshot"]()[1]["cpuUsedPercent"] for _ in range(2)] == [10, 80]
    assert run.call_count == 7
    cache.chmod(0o755)
    assert probe["cache_dir"]() is None

with patch("subprocess.check_output", return_value=json.dumps([sample])) as run:
    remote(link, config, Path("/short path"))
    assert run.call_args.args[0][-4:-2] == ("-S", "/short path/%C")
    assert "-oControlPersist=10m" in run.call_args.args[0]
    remote(link, config, Path("/too-long" * 10))
    assert "-oControlMaster=auto" not in run.call_args.args[0]

cpu = psutil.cpu_times(percpu=True)[0]._replace
start = [cpu(idle=0, user=0), cpu(idle=0, user=0)]
end = [cpu(idle=0, user=1), cpu(idle=0.5, user=0.5)]
with patch("psutil.cpu_times", side_effect=[start, end]), patch("time.sleep") as pause:
    assert probe["local"]()["cpuUsedPercent"] == 75
    pause.assert_called_once_with(0.25)

with patch("subprocess.check_output", return_value=json.dumps([sample])) as run:
    remote(link, config, Path("/cache/%h"))
    assert "-S" not in run.call_args.args[0]
