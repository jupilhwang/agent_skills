#!/usr/bin/env bash
# Rebuild ~/.claude/skills as per-skill symlinks into ~/.agents/skills, minus the exclude list.
set -euo pipefail
src="$HOME/.agents/skills"; dst="$HOME/.claude/skills"; ex="$HOME/.agents/claude-skills-exclude.txt"
[ -L "$dst" ] && { echo "$dst is still a symlink; move it away first" >&2; exit 1; }
mkdir -p "$dst"
find "$dst" -maxdepth 1 -type l -delete
for d in "$src"/*/; do
  n=$(basename "$d")
  [ -f "$d/SKILL.md" ] || continue
  grep -qE "^${n}[[:space:]]" "$ex" && continue
  ln -s "../../.agents/skills/$n" "$dst/$n"
done
echo "linked $(find "$dst" -maxdepth 1 -type l | wc -l) skills"
