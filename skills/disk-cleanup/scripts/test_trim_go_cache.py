import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from trim_go_cache import main, trim_cache


class TrimCacheTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "cache"
        self.bucket = self.root / "ab"
        self.bucket.mkdir(parents=True)
        self.now = 1_000_000

    def file(self, name, age=10_000):
        path = self.bucket / name
        path.write_bytes(b"cache" * 1024)
        os.utime(path, (self.now - age, self.now - age))
        return path

    def run_trim(self, **kwargs):
        kwargs.setdefault("min_age_hours", 2)
        return trim_cache(self.root, now=self.now, progress=lambda _: None, **kwargs)

    def test_dry_run_measures_without_removing(self):
        old = self.file("ab" + "0" * 62 + "-d")
        result = self.run_trim()
        self.assertTrue(old.exists())
        self.assertEqual(result.eligible_files, 1)
        self.assertEqual(result.eligible_allocated_bytes, old.stat().st_blocks * 512)
        self.assertEqual(result.removed_files, 0)

    def test_apply_preserves_recent_boundary_and_unrecognized_files(self):
        old = self.file("ab" + "0" * 62 + "-d")
        recent = self.file("ab" + "1" * 62 + "-a", age=60)
        boundary = self.file("ab" + "2" * 62 + "-d", age=7200)
        unknown = self.file("notes.txt")
        misplaced = self.file("cd" + "0" * 62 + "-d")
        directory = self.bucket / ("ab" + "3" * 62 + "-d")
        directory.mkdir()
        result = self.run_trim(apply=True)
        self.assertFalse(old.exists())
        self.assertTrue(all(p.exists() for p in [recent, boundary, unknown, misplaced, directory]))
        self.assertEqual(result.removed_files, 1)
        self.assertGreater(result.unlinked_allocated_bytes, 0)

    def test_symlinks_never_delete_targets(self):
        outside = self.base / "outside"
        outside.mkdir()
        target = outside / ("ab" + "0" * 62 + "-d")
        target.write_text("keep")
        os.utime(target, (0, 0))
        (self.bucket / target.name).symlink_to(target)
        (self.root / "cd").symlink_to(outside, target_is_directory=True)
        self.assertEqual(self.run_trim(apply=True).removed_files, 0)
        self.assertEqual(target.read_text(), "keep")
        alias = self.base / "alias"
        alias.symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(OSError):
            trim_cache(alias, apply=True, now=self.now)

    def test_missing_cache_is_a_noop(self):
        self.assertEqual(trim_cache(self.base / "absent", apply=True).removed_files, 0)

    def test_default_retains_last_day(self):
        recent = self.file("ab" + "0" * 62 + "-d", age=23 * 3600)
        old = self.file("ab" + "1" * 62 + "-d", age=26 * 3600)
        result = trim_cache(self.root, apply=True, now=self.now)
        self.assertTrue(recent.exists())
        self.assertFalse(old.exists())
        self.assertEqual(result.removed_files, 1)

    def test_unlink_failure_is_reported(self):
        old = self.file("ab" + "0" * 62 + "-d")
        with patch("trim_go_cache.os.unlink", side_effect=PermissionError("denied")):
            result = self.run_trim(apply=True)
        self.assertTrue(old.exists())
        self.assertEqual(result.removed_files, 0)
        self.assertEqual(result.errors, 1)

    def test_cli_defaults_to_dry_run(self):
        old = self.file("ab" + "0" * 62 + "-d")
        with patch("trim_go_cache.Path.home", return_value=self.base), \
                patch("trim_go_cache.sys.platform", "darwin"), \
                patch("trim_go_cache.trim_cache") as clean, patch("builtins.print"):
            from trim_go_cache import Result
            clean.return_value = Result()
            self.assertEqual(main([]), 0)
            self.assertFalse(clean.call_args.kwargs["apply"])
            self.assertEqual(clean.call_args.kwargs["min_age_hours"], 24)
            self.assertEqual(clean.call_args.args[0], self.base / "Library/Caches/go-build")
        self.assertTrue(old.exists())

    def test_unsafe_ages_are_rejected(self):
        for age in [0, -1, 1.99, float("nan"), float("inf")]:
            with self.subTest(age=age), self.assertRaises(ValueError):
                self.run_trim(apply=True, min_age_hours=age)


if __name__ == "__main__":
    unittest.main()
