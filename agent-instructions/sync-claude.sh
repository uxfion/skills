#!/usr/bin/env bash
# Bring the Claude Code configuration on this machine in line with the shared setup.
#
# With `rec`, each account has a folder of its own, ~/.rec/claude/accounts/*/config, and
# ~/.claude is not read: every account gets the settings, and links to ~/.claude/CLAUDE.md
# and to the skills in ~/.agents/skills.
# Without it there is one folder, ~/.claude or $CLAUDE_CONFIG_DIR: it gets the settings;
# CLAUDE.md is there already, and `npx skills` links the skills.
#
# Settings: the keys of claude-settings.jsonc replace those in settings.json, the others
# stay, and a backup is made first.
#
# Usage: sync-claude.sh [-n]   (-n: say what would change, change nothing)
set -euo pipefail
shopt -s nullglob

here=$(cd "$(dirname "$0")" && pwd)
DRY=0; [[ "${1:-}" == "-n" ]] && DRY=1
run() { if ((DRY)); then echo "    [预览] $*"; else "$@"; fi; }
command -v jq >/dev/null || { echo "需要先装 jq"; exit 1; }

# Whole-line comments only: that is all claude-settings.jsonc uses.
shared=$(sed -E 's#^[[:space:]]*//.*$##' "$here/claude-settings.jsonc" | jq -c .)

settings() {  # shared top-level keys replaced, the rest kept
  local f="$1/settings.json" now='{}' new
  [[ -e "$f" ]] && now=$(jq . "$f")
  new=$(jq --argjson s "$shared" '. + $s' <<<"$now")
  if [[ "$(jq -S . <<<"$new")" == "$(jq -S . <<<"$now")" ]]; then echo "  设置：已一致"; return; fi
  echo "  设置：写入 $(jq -r 'keys|join("、")' <<<"$shared")"
  ((DRY)) && return
  [[ -e "$f" ]] && cp -p "$f" "$f.bak-$(date +%Y%m%d-%H%M%S)"
  printf '%s\n' "$new" > "$f"
}

instructions() {  # link to the one in ~/.claude
  local src="$HOME/.claude/CLAUDE.md" l="$1/CLAUDE.md"
  if [[ -e "$l" && "$(readlink "$l" || true)" == "$src" ]]; then echo "  全局指令：已一致"
  elif [[ -e "$l" ]]; then echo "  全局指令：⚠️  $l 是单独的一份，没有动它"
  elif [[ ! -e "$src" ]]; then echo "  全局指令：⚠️  还没有 $src，写好后再运行一次"
  else echo "  全局指令：加链接"; run ln -s "$src" "$l"; fi
}

skills() {  # link each one in ~/.agents/skills, drop broken links
  local s l n=0
  for s in "$HOME"/.agents/skills/*/; do
    s=${s%/}; l="$1/skills/${s##*/}"
    [[ -e "$l" || -L "$l" ]] && continue
    echo "  skill：加 ${s##*/}"; run ln -s "$s" "$l"; n=1
  done
  for l in "$1"/skills/*; do
    [[ -L "$l" && ! -e "$l" ]] || continue
    echo "  skill：清掉失效的 ${l##*/}"; run rm "$l"; n=1
  done
  ((n)) || echo "  skill：已一致"
}

undecided() {  # skills the claude.ai account synced that the list says nothing about
  local s k
  for s in "$1"/skills/synced/*/*/; do
    k="anthropic-skills:$(basename "$s")"
    jq -e --arg k "$k" '.skillOverrides | has($k)' <<<"$shared" >/dev/null || echo "  skill：⚠️  名单里没有 $k"
  done | sort -u
}

accounts=("$HOME"/.rec/claude/accounts/*/config)
if ((${#accounts[@]})); then
  for d in "${accounts[@]}"; do
    echo "$d"
    [[ -d "$d/skills" ]] || run mkdir -p "$d/skills"
    settings "$d"; instructions "$d"; skills "$d"; undecided "$d"
  done
else
  d="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
  echo "$d"
  [[ -d "$d" ]] || run mkdir -p "$d"
  settings "$d"; undecided "$d"
fi
