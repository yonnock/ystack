---
name: disk-cleanup
description: Reclaim disk space on this Mac by trimming older Go build cache, clearing npm cache, and optionally thinning local Time Machine snapshots. Use when asked to clean the disk, free storage, Speicherplatz freigeben, or repeat an established disk cleanup. Not for deleting personal files or scheduling automatic cleanup.
---

# Disk cleanup

Run a measured, bounded cleanup. Use the same workflow for Claude and Codex.

## Scope and authorization

A request to clean the disk authorizes disposable cache cleanup. Keep personal
files, Downloads, Trash, project files, dependencies, Docker images/volumes,
databases, installed apps, model downloads, and external backups intact.

Local Time Machine snapshots are restore points, not caches. Thin them only when
the user explicitly authorizes it in the current conversation; reuse approval
already given there. Reading this skill alone does not authorize snapshot removal.
If approval is missing, finish the cache cleanup before asking about snapshots.

## Workflow

1. Record the baseline with `df -k /System/Volumes/Data` and list local snapshots
   with `tmutil listlocalsnapshots /`. These commands are for macOS; stop and adapt
   if the host differs. Announce the preserved scope briefly.
2. Run the bundled helper using its absolute path, resolved relative to this
   `SKILL.md`:

   ```sh
   python3 <skill-dir>/scripts/trim_go_cache.py --apply
   ```

   Without `--apply`, it only measures eligible files. For an authorized cleanup,
   use one apply pass instead of scanning millions of files twice. The default
   keeps entries modified within 24 hours and only unlinks recognized Go cache
   files in `~/Library/Caches/go-build`. It skips links and preserves directories.
   It reports progress and failures. Go's cache interface recommends retaining
   the last day's use; its usage mtimes can lag by an hour. Keep builds running;
   a full `go clean -cache` is not the default during concurrent work.

   For an explicitly requested aggressive cleanup, or a repeat whose two-hour
   cutoff was explicitly accepted in the current conversation, add
   `--min-age-hours 2`. Explain that this can disrupt long-running builds or
   tests and cause recompilation. An age cutoff does not lock out concurrent
   access. Do not infer approval for this mode merely from reading this skill.
3. If npm is installed, run `npm cache clean --force`. This clears npm's download
   cache, not `node_modules`, global tools, or the separate `_npx` directory.
   Report command failures; keep going with independent work.
4. If snapshot thinning is authorized and snapshots exist, run one bounded pass:

   ```sh
   tmutil thinlocalsnapshots / 200000000000 4
   ```

   Prefer this after cache deletion so retained deleted blocks can be reclaimed.
   The requested byte count is a target, not a cap or promise. Preserve external
   backups. If permission is denied, report it instead of silently escalating.
   Verify remaining snapshots; do not loop until all restore points are gone.
5. Wait for all started commands, then read `df -k /System/Volumes/Data` again.
   Report available GiB, before/after usage, cache bytes unlinked, and snapshot
   count actually thinned. A successful command with no listed deletions removed
   no snapshots. Note skipped files or failures that limit completion.

## Measurement and stopping

- Use `1024**2` to convert `df -k` available blocks to GiB. Cache `st_blocks * 512`
  measures allocated bytes associated with unlinked files, not reclaimed physical
  space. Snapshots, APFS sharing, open files, and concurrent work can make these
  numbers differ. Describe the `df` difference as an observed net change, not as
  space exclusively freed by this run.
- Avoid recursive whole-home scans and repeated cache-size scans. The helper
  measures while cleaning. Poll independent jobs together and provide a short
  progress update at least once a minute.
- Finish after one cache pass, optional npm cleanup, one authorized snapshot
  pass, and verification. If space remains critically low, inspect measured
  contributors and propose specific next targets; keep the preserved scope.
- Repeated rapid cache growth is worth mentioning, but changing build settings,
  backup exclusions, or installing scheduled cleaners is a separate task.
- A scheduled job may already trim the Go cache (`launchctl list | grep -i cache`).
  If one exists, read the last line of its log before a manual pass and report it.

## Verification of this skill

Run `python3 -B -m unittest discover -s <skill-dir>/scripts -p 'test_*.py'`.
Tests use temporary fixtures and never clean the real cache.
