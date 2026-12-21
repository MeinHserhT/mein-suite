#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${MEIN_SUITE_REPO:-https://github.com/MeinHserhT/mein-suite.git}"
MODE="global"
WORKSPACE_DIR=""
REF="main"
UNINSTALL=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: install.sh [options]

Install, update, or uninstall the mein-suite Antigravity plugin.

Options:
  --global            Install globally to ~/.gemini/config/plugins/mein-suite (default)
  --workspace <dir>   Install into <dir>/.agents/plugins/mein-suite
  --ref <branch|tag>  Git branch or tag to install (default: main)
  --uninstall         Remove the installed mein-suite plugin directory
  --dry-run           Print planned actions without changing files
  -h, --help          Show this help message

Environment:
  MEIN_SUITE_REPO     Override repository URL or local path
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --global)
      MODE="global"
      shift
      ;;
    --workspace)
      [[ $# -ge 2 ]] || { echo "Error: --workspace requires a directory path" >&2; exit 2; }
      MODE="workspace"
      WORKSPACE_DIR="$2"
      shift 2
      ;;
    --ref)
      [[ $# -ge 2 ]] || { echo "Error: --ref requires a branch or tag name" >&2; exit 2; }
      REF="$2"
      shift 2
      ;;
    --uninstall)
      UNINSTALL=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Error: unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ "$MODE" == "global" ]]; then
  TARGET="$HOME/.gemini/config/plugins/mein-suite"
else
  TARGET="${WORKSPACE_DIR%/}/.agents/plugins/mein-suite"
fi

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

if [[ "$UNINSTALL" -eq 1 ]]; then
  if [[ ! -e "$TARGET" ]]; then
    echo "Nothing to remove: $TARGET does not exist."
    exit 0
  fi
  if [[ ! -f "$TARGET/plugin.json" ]] || ! grep -q '"mein-suite"' "$TARGET/plugin.json"; then
    echo "Refusing to remove $TARGET: missing mein-suite plugin.json marker." >&2
    exit 1
  fi
  run rm -rf "$TARGET"
  echo "Removed mein-suite from $TARGET"
  exit 0
fi

command -v git >/dev/null 2>&1 || { echo "Error: git is required." >&2; exit 1; }

if [[ -d "$TARGET/.git" ]]; then
  echo "Updating mein-suite in $TARGET (ref: $REF)..."
  if [[ -n "$(git -C "$TARGET" status --porcelain)" ]]; then
    echo "Refusing to update $TARGET: local uncommitted changes exist." >&2
    exit 1
  fi
  run git -C "$TARGET" fetch --depth=1 origin "$REF"
  if [[ "$DRY_RUN" -eq 0 ]]; then
    if git -C "$TARGET" show-ref --verify --quiet "refs/remotes/origin/$REF"; then
      git -C "$TARGET" checkout -q -B "$REF" "refs/remotes/origin/$REF"
    else
      git -C "$TARGET" checkout -q FETCH_HEAD
    fi
  else
    echo "[dry-run] git -C $TARGET checkout $REF"
  fi
elif [[ -e "$TARGET" ]]; then
  echo "Refusing to overwrite $TARGET: directory exists and is not a git clone." >&2
  exit 1
else
  echo "Installing mein-suite to $TARGET (ref: $REF)..."
  run mkdir -p "$(dirname "$TARGET")"
  run git clone --depth=1 --branch "$REF" "$REPO_URL" "$TARGET"
fi

echo "Done. mein-suite is ready at: $TARGET"
