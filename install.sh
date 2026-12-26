#!/usr/bin/env bash
# Install ystack and the third-party skills listed in README.md, globally,
# for Claude Code and Codex. Requires Node.js (npx).
#
#   ./install.sh             ystack plus third-party skills
#   ./install.sh --own-only  ystack only
set -euo pipefail

AGENTS=(claude-code codex)
failed=""

# add REPO SKILL...   ('*' installs every skill of the repository)
# --copy: symlinks from the shared skills directory break when the agent's
# skills directory is itself a symlink (for example a Stow checkout).
add() {
    local repo=$1
    shift
    printf '\n== %s\n' "$repo"
    # One unreachable source must not keep the others from installing.
    npx --yes skills add "$repo" --global --agent "${AGENTS[@]}" --skill "$@" --copy --yes ||
        failed="$failed $repo"
}

finish() {
    [[ -z "$failed" ]] && exit 0
    printf '\nNot installed:%s\n' "$failed" >&2
    exit 1
}

if ! command -v npx >/dev/null 2>&1; then
    echo "npx not found. Install Node.js first." >&2
    exit 1
fi

add yonnock/ystack '*'

if [[ "${1:-}" == "--own-only" ]]; then
    finish
fi

add t3dotgg/tstack '*'
add mattpocock/skills '*'
add yonnock/wt wt
add vercel-labs/skills find-skills
add vercel-labs/agent-desktop agent-desktop
add yetone/kill-ai-slop kill-ai-slop
add cloudflare/security-audit-skill security-audit
add latent-spaces/brag brag brag-slim
add caldoai/skills untangle-codebase
add vercel-labs/agent-browser agent-browser
add vercel-labs/agent-skills vercel-react-best-practices web-design-guidelines
add upstash/context7 find-docs
add blader/humanizer humanizer
add DietrichGebert/ponytail ponytail
add ayghri/i-have-adhd i-have-adhd

finish
