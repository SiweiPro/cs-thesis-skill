#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage: $0 <thesis-project-dir>"
  exit 1
fi

TARGET_DIR="$1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TEMPLATE_DIR="$REPO_ROOT/plan-template"

mkdir -p "$TARGET_DIR/plan" "$TARGET_DIR/figures"

for f in thesis-overview.md progress.md stage-gates.md; do
  if [ -f "$TARGET_DIR/plan/$f" ]; then
    echo "[skip] $TARGET_DIR/plan/$f already exists"
  else
    cp "$TEMPLATE_DIR/$f" "$TARGET_DIR/plan/$f"
    echo "[created] $TARGET_DIR/plan/$f"
  fi
done

echo ""
echo "Initialized CS thesis planning workspace in: $TARGET_DIR/plan"
echo "Next step: start with thesis-brainstorming to fill plan/thesis-overview.md."
