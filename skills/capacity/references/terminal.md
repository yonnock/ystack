# Terminal setup and recovery

T3 agents can use the skill directly. The optional terminal command uses
[uv](https://docs.astral.sh/uv/) and psutil on macOS and Linux. It does not
read T3 credentials. The first run downloads psutil into uv's cache.

After installing the skill, run this on each host. Adjust the skill path for
your agent. The link follows skill updates. Do not replace an unrelated command.

```sh
mkdir -p ~/.local/bin
ln -s ~/.agents/skills/capacity/scripts/ystack ~/.local/bin/ystack
ystack capacity                 # local and linked hosts
ystack capacity --json          # array, one row per host
ystack capacity --refresh       # rediscover links immediately
ystack capacity --local         # no T3 or SSH needed
```

Include ~/.local/bin in PATH. If the installer stripped executable bits,
use `uv run --script ~/.agents/skills/capacity/scripts/ystack capacity`.

## Add a machine

Link it in T3. That is enough for agents, but the terminal needs an SSH
alias to show metrics, not just the machine name. T3 tools expose
metrics; the terminal's `t3 environment list --json` exposes only link status.
For direct terminal measurements, map each trusted environment ID to an existing
SSH alias in `$XDG_CONFIG_HOME/ystack/ssh.json` (default ~/.config/ystack/ssh.json)
on the calling host. Example:

```json
{"environment-id-from-t3": "build-worker"}
```

Use a simple SSH name (letters, digits, underscores, dots or hyphens), not
`user@host`. Set the user in your SSH config. Only configured aliases are contacted, never a label supplied by a peer.
SSH runs the installed command with `--local --json` in parallel, without
forwarding an agent or prompting. No recursive discovery. Verify the mapping
when a host changes. Remove the entry to stop probing it.

## Repeated checks

Only T3 link IDs, names and reachability are cached for 60 seconds per T3
profile. Run `ystack capacity --refresh` after linking or unlinking a machine
or changing its availability. The SSH alias file is read on every call.
CPU, RAM and disk readings are always live.

The CLI reuses its own SSH connections for up to 60 seconds of inactivity.
No SSH configuration changes are needed. Both shortcuts require a private
`$XDG_CACHE_HOME/ystack` directory (default `~/.cache/ystack`, mode 0700).
A long socket path disables SSH reuse. If the cache is unavailable the CLI
still works, but discovery runs every time.

## Interpret and troubleshoot

- The CLI samples each logical CPU for 250 ms, uses OS-available RAM and reports
  the home filesystem in decimal GB. Its JSON reports CPU **used** percent;
  the text shows free percent. Unlike T3 it does not measure pressure or
  adjust for T3 resource limits. Prefer T3 readings when available.
- A row with `status` has no measurement. A successful exit can include such
  rows. If discovery fails, run `t3 environment list --json` and check T3 is
  running. For missing T3 `machine` fields, check both server versions.
- For SSH failures, test `ssh -o BatchMode=yes build-worker '~/.local/bin/ystack capacity --local --json'`.
  Check the existing host key, noninteractive PATH, uv and skill installation.
  A timeout affects that row only. Use the T3 tools if SSH isn't available.
- For invalid configuration, fix the JSON object. To remove the CLI, unlink
  only the symlink you created and remove your alias entries. Idle SSH connections expire on their own.
