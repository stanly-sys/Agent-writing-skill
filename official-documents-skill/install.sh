#!/usr/bin/env bash
# Install the official-documents skill for Claude Code, Codex and other agents.
#
#   curl -fsSL https://raw.githubusercontent.com/OWNER/REPO/main/install.sh | bash
#   ./install.sh                      # from a local clone
#   ./install.sh --project            # install into ./.claude/skills etc. instead of your home folder
#
# Copies skills/official-documents into each agent's skills folder:
#   ~/.claude/skills   (Claude Code)
#   ~/.codex/skills    (Codex, older versions)
#   ~/.agents/skills   (Codex and other agents using the shared location)
set -euo pipefail

REPO_URL="${OFFICIAL_DOCS_REPO:-https://github.com/OWNER/REPO.git}"
SKILL="official-documents"
scope="home"; [ "${1:-}" = "--project" ] && scope="project"

src_dir=""
here="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [ -n "$here" ] && [ -f "$here/skills/$SKILL/SKILL.md" ]; then
  src_dir="$here/skills/$SKILL"
else
  command -v git >/dev/null || { echo "git is required" >&2; exit 1; }
  tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
  git clone --depth 1 --quiet "$REPO_URL" "$tmp/repo"
  src_dir="$tmp/repo/skills/$SKILL"
fi

if [ "$scope" = "project" ]; then base="$PWD"; else base="$HOME"; fi
for dir in "$base/.claude/skills" "$base/.codex/skills" "$base/.agents/skills"; do
  mkdir -p "$dir"
  rm -rf "${dir:?}/$SKILL"
  cp -R "$src_dir" "$dir/$SKILL"
  echo "Installed $SKILL -> $dir/$SKILL"
done
chmod +x "$base"/.{claude,codex,agents}/skills/$SKILL/scripts/*.{sh,py,js} 2>/dev/null || true

cat <<'EOF'

Done. Restart your agent to load the skill.
Optional tools the skill uses (install what you need):
  npm install -g docx @mermaid-js/mermaid-cli
  pip install pymupdf pillow matplotlib
  graphviz, librsvg (rsvg-convert), libreoffice  -- via your package manager
EOF
