#!/usr/bin/env bash
# Counts commits co-authored by Claude per repository, as evidence of real pipeline usage.
# Usage: ./claude_commit_stats.sh [--since YYYY-MM-DD] REPO_DIR [REPO_DIR ...]
set -euo pipefail

since=""
if [[ "${1:-}" == "--since" ]]; then
  since="${2:?--since needs a date}"
  shift 2
fi

if [[ $# -eq 0 ]]; then
  echo "Usage: $0 [--since YYYY-MM-DD] REPO_DIR [REPO_DIR ...]" >&2
  exit 2
fi

since_args=()
[[ -n "$since" ]] && since_args=(--since="$since")

printf "repo,total_commits,claude_coauthored,share_pct,first_commit,last_commit\n"
for repo in "$@"; do
  if ! git -C "$repo" rev-parse --git-dir >/dev/null 2>&1; then
    echo "skip: $repo is not a git repository" >&2
    continue
  fi
  total=$(git -C "$repo" rev-list --count HEAD "${since_args[@]}")
  claude=$(git -C "$repo" log "${since_args[@]}" -i --grep="Co-Authored-By: Claude" --format=%H | wc -l | tr -d ' ')
  share=0
  (( total > 0 )) && share=$(( claude * 100 / total ))
  first=$(git -C "$repo" log "${since_args[@]}" --reverse --format=%as | head -n1)
  last=$(git -C "$repo" log "${since_args[@]}" -n1 --format=%as)
  printf "%s,%s,%s,%s,%s,%s\n" "$(basename "$(realpath "$repo")")" "$total" "$claude" "$share" "${first:-}" "${last:-}"
done
