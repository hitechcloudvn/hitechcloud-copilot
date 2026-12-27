#!/usr/bin/env sh
# Install the HiTechCloud plugin into GitHub Copilot CLI.
# Usage: sh scripts/install.sh            (from GitHub)
#        sh scripts/install.sh --local    (from this checkout)
set -eu
if ! command -v copilot >/dev/null 2>&1; then
  echo "GitHub Copilot CLI not found. Install it first: npm install -g @github/copilot" >&2
  exit 1
fi
source="hitechcloudvn/hitechcloud-copilot"
if [ "${1:-}" = "--local" ]; then
  source=$(cd "$(dirname "$0")/.." && pwd)
fi
copilot plugin marketplace add "$source"
copilot plugin install hitechcloud@hitechcloud
echo
echo "Done. Start copilot, run /mcp, select hitechcloud and sign in with HiTechCloud ID."
