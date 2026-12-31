#!/usr/bin/env bash
# Get the attention of the person at this Mac.
#   alarm.sh start "reason"   ring now, then every 2 minutes, 5 times at most
#   alarm.sh stop             stop ringing
#   alarm.sh test             ring once
# ALARM_SOUND, ALARM_EVERY (seconds) and ALARM_TIMES override the defaults.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
sound=${ALARM_SOUND:-$here/alarm.wav}
every=${ALARM_EVERY:-120}
times=${ALARM_TIMES:-5}
state=${XDG_STATE_HOME:-$HOME/.local/state}/mega-orchestrator
active=$state/alarm-active # holds the id of the alarm that may ring

command -v afplay >/dev/null || { echo "afplay not found: this needs macOS" >&2; exit 1; }

case "${1:-}" in
start)
    reason=${2:?usage: alarm.sh start "reason"}
    [[ -r $sound ]] || { echo "sound not found: $sound" >&2; exit 1; }
    mkdir -p "$state"
    id=$$-$RANDOM
    echo "$id" >"$active"
    # Detached, so it keeps ringing after the agent's turn. Each round checks
    # that it is still the active alarm; stop and a newer start both end it.
    (
        trap '' HUP
        for ((i = 0; i < times; i++)); do
            ((i == 0)) || sleep "$every"
            [[ $(cat "$active" 2>/dev/null) == "$id" ]] || exit 0
            osascript - "$reason" >/dev/null 2>&1 <<'AS' || true
on run argv
    display notification (item 1 of argv) with title "Mega-orchestrator" subtitle "Needs you now"
end run
AS
            afplay "$sound" || true
        done
        [[ $(cat "$active" 2>/dev/null) == "$id" ]] && rm -f "$active"
    ) </dev/null >/dev/null 2>&1 &
    if [[ $(osascript -e 'output muted of (get volume settings)' 2>/dev/null) == true ]]; then
        echo "ringing, but this Mac is muted"
    else
        echo "ringing"
    fi
    ;;
stop)
    rm -f "$active"
    pkill -f "^afplay $sound\$" || true
    echo "stopped"
    ;;
test) afplay "$sound" ;;
*)
    sed -n '2,6s/^# \{0,1\}//p' "${BASH_SOURCE[0]}" >&2
    exit 2
    ;;
esac
