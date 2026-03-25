#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

export YOSKILLS_TARGET_NAME="Codex"
export YOSKILLS_TARGET_DIR="${YOSKILLS_TARGET_DIR:-$HOME/.codex/skills}"

exec -a "$0" "$SCRIPT_DIR/install.sh" "$@"
