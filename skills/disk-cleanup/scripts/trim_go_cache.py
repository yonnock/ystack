#!/usr/bin/env python3
"""Trim recognized macOS Go cache files; dry-run unless --apply is supplied."""

import argparse
from dataclasses import asdict, dataclass
import json
import math
import os
from pathlib import Path
import re
import stat
import sys
import time


BUCKET = re.compile(r"[0-9a-f]{2}")
CACHE_FILE = re.compile(r"[0-9a-f]{64}-[ad]")


@dataclass
class Result:
    eligible_files: int = 0
    eligible_allocated_bytes: int = 0
    removed_files: int = 0
    unlinked_allocated_bytes: int = 0
    errors: int = 0


def trim_cache(root, *, apply=False, min_age_hours=24, now=None, progress=print):
    if not math.isfinite(min_age_hours) or min_age_hours < 2:
        raise ValueError("min_age_hours must be finite and at least 2")
    cutoff = (time.time() if now is None else now) - min_age_hours * 3600
    result = Result()
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    try:
        root_fd = os.open(root, flags)
    except FileNotFoundError:
        return result

    last_report = time.monotonic()
    try:
        with os.scandir(root_fd) as buckets:
            for bucket in buckets:
                if not BUCKET.fullmatch(bucket.name):
                    continue
                if not bucket.is_dir(follow_symlinks=False):
                    continue
                try:
                    bucket_fd = os.open(bucket.name, flags, dir_fd=root_fd)
                except FileNotFoundError:
                    continue
                except OSError as error:
                    result.errors += 1
                    progress(f"Skipped bucket {bucket.name}: {error}")
                    continue
                try:
                    with os.scandir(bucket_fd) as entries:
                        for entry in entries:
                            if not CACHE_FILE.fullmatch(entry.name):
                                continue
                            if not entry.name.startswith(bucket.name):
                                continue
                            try:
                                info = entry.stat(follow_symlinks=False)
                                if not stat.S_ISREG(info.st_mode) or info.st_mtime >= cutoff:
                                    continue
                                allocated = info.st_blocks * 512
                                result.eligible_files += 1
                                result.eligible_allocated_bytes += allocated
                                if apply:
                                    os.unlink(entry.name, dir_fd=bucket_fd)
                                    result.removed_files += 1
                                    result.unlinked_allocated_bytes += allocated
                            except FileNotFoundError:
                                continue
                            except OSError as error:
                                result.errors += 1
                                progress(f"Skipped {bucket.name}/{entry.name}: {error}")
                finally:
                    os.close(bucket_fd)
                if time.monotonic() - last_report >= 20:
                    progress(json.dumps(asdict(result), sort_keys=True))
                    last_report = time.monotonic()
    finally:
        os.close(root_fd)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="unlink eligible cache files")
    parser.add_argument("--min-age-hours", type=float, default=24, help="minimum 2; default 24")
    args = parser.parse_args(argv)
    if sys.platform != "darwin":
        parser.error("this helper targets the macOS Go build cache")
    if not math.isfinite(args.min_age_hours) or args.min_age_hours < 2:
        parser.error("--min-age-hours must be finite and at least 2")
    root = Path.home() / "Library/Caches/go-build"
    print(f"{'APPLY' if args.apply else 'DRY RUN'}: {root}", flush=True)
    try:
        result = trim_cache(
            root, apply=args.apply, min_age_hours=args.min_age_hours,
            progress=lambda message: print(message, flush=True),
        )
    except OSError as error:
        print(f"Cache cleanup failed: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"apply": args.apply, **asdict(result)}, sort_keys=True), flush=True)
    return 1 if result.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
