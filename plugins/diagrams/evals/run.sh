#!/bin/bash
# Asks a harness, with its real global instructions and installed skill, each
# question in cases.txt. Writes one report with the expected kind of visual
# above each reply, for you or an agent to read. It gives no verdict.
#
#   ./run.sh <freehand|codex|claude>
#
# Cases run in parallel in an empty folder. Each uses your own subscription.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
HARNESS="${1:-}"

ask() {
  case "$HARNESS" in
    freehand) freehand -p "$1" ;;
    codex) codex exec --ephemeral --skip-git-repo-check -s workspace-write "$1" ;;
    claude) claude -p --no-session-persistence "$1" ;;
  esac
}

case "$HARNESS" in freehand|codex|claude) ;; *) sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'; exit 2 ;; esac

OUT="$(mktemp -d)"
mkdir "$OUT/work" && cd "$OUT/work" || exit 1
# Started from an agent, the harness must not inherit that agent's identity.
unset CLAUDECODE CLAUDE_CODE_ENTRYPOINT

n=0
while IFS= read -r line; do
  n=$((n + 1))
  ask "${line#* | }" </dev/null >"$OUT/$n.md" 2>"$OUT/$n.log" &
done <"$HERE/cases.txt"
wait

n=0; missing=0
while IFS= read -r line; do
  n=$((n + 1))
  printf '# %s. %s\n\n**Expected: %s**\n\n' "$n" "${line#* | }" "${line%% | *}"
  if [ -s "$OUT/$n.md" ]; then cat "$OUT/$n.md"; else echo "No reply, see $OUT/$n.log"; missing=$((missing + 1)); fi
  printf '\n\n---\n\n'
done <"$HERE/cases.txt" >"$OUT/report.md"
echo "$((n - missing))/$n replies from $HARNESS, to read in $OUT/report.md"
[ "$missing" -eq 0 ]
