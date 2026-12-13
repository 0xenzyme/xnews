#!/usr/bin/env bash
# Mirror /workspace/News/<cat>/*.md -> docs/<cat>/ (adds, updates, deletions), commit, push via gh-authenticated git.
# Bilingual: foo.md (zh) and foo.en.md (en) are both mirrored; generated index.md / index.en.md are skipped.
set -euo pipefail
SRC=/workspace/News; REPO=/workspace/news-site
cd "$REPO"
# Local identity for commits on this box (repo-scoped, not global)
git config user.name "0xenzyme"
git config user.email "11206822+0xenzyme@users.noreply.github.com"
git pull -q --rebase origin main

# Refuse to publish a changed report that is an outline or contains pipeline notes.
# Only files that differ from the current docs copy are checked, so older editions
# that are not part of this publish are left alone.
CHECK="$REPO/scripts/check_reports.py"
changed=()
for c in Daily Chinese-Topics English-Topics; do
  for f in "$SRC/$c"/*.md; do
    [ -e "$f" ] || continue
    n=$(basename "$f")
    case "$n" in index.md|index.*.md) continue;; esac
    if [ ! -e "docs/$c/$n" ] || ! cmp -s "$f" "docs/$c/$n"; then
      changed+=("$f")
    fi
  done
done
if [ "${#changed[@]}" -gt 0 ]; then
  if [ ! -f "$CHECK" ]; then
    echo "publish check missing: $CHECK" >&2
    exit 1
  fi
  if ! python3 "$CHECK" "${changed[@]}"; then
    echo "publish blocked: rewrite the failing pages, then sync again" >&2
    exit 1
  fi
fi

for c in Daily Chinese-Topics English-Topics; do
  mkdir -p "$SRC/$c" "docs/$c"
  for f in "$SRC/$c"/*.md; do [ -e "$f" ] || continue; n=$(basename "$f"); case "$n" in index.md|index.*.md) continue;; esac
    cmp -s "$f" "docs/$c/$n" || cp "$f" "docs/$c/$n"; done
  for f in "docs/$c"/*.md; do [ -e "$f" ] || continue; n=$(basename "$f"); case "$n" in index.md|index.*.md) continue;; esac
    [ -e "$SRC/$c/$n" ] || git rm -q "$f"; done
done
git add -A docs
if git diff --cached --quiet; then echo "no changes"; exit 0; fi
git commit -q -m "sync reports $(date '+%Y-%m-%d %H:%M')"
git push -q origin main
echo "pushed; watch: gh run list -R 0xenzyme/xnews"
