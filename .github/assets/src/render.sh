#!/usr/bin/env bash
# Re-render the README images from the HTML sources in this folder.
# Needs Google Chrome (or set CHROME to a Chromium/Edge binary) and internet for Google Fonts.
# Usage: bash .github/assets/src/render.sh
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
out="$(cd "$here/.." && pwd)"
CHROME="${CHROME:-}"
if [ -z "$CHROME" ]; then
  for c in google-chrome google-chrome-stable chromium chromium-browser \
           "/c/Program Files/Google/Chrome/Application/chrome.exe" \
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; do
    if command -v "$c" >/dev/null 2>&1 || [ -x "$c" ]; then CHROME="$c"; break; fi
  done
fi
[ -n "$CHROME" ] || { echo "Chrome not found; set CHROME=/path/to/chrome" >&2; exit 1; }

url() {  # file URL that works in Git Bash on Windows and on macOS/Linux
  local p="$1"
  if command -v cygpath >/dev/null 2>&1; then p="$(cygpath -m "$p")"; fi
  printf 'file:///%s' "${p#/}" | sed 's/ /%20/g'
}

# Height of the element with id="card", measured after web fonts load.
measure() {
  local tmp; tmp="$(mktemp -d)/m.html"
  sed 's#</body>#<script>document.fonts.ready.then(()=>document.body.dataset.h=document.getElementById("card").offsetHeight)</script></body>#' "$1" > "$tmp"
  "$CHROME" --headless=new --disable-gpu --virtual-time-budget=10000 --dump-dom "$(url "$tmp")" 2>/dev/null \
    | grep -o 'data-h="[0-9]*"' | grep -o '[0-9]*'
}

shot() {  # shot <name> <width> <height> [scale, default 2]
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor="${4:-2}" \
    --default-background-color=00000000 --window-size="$2,$3" --virtual-time-budget=10000 \
    --screenshot="$out/$1.png" "$(url "$here/$1.html")" 2>/dev/null
  echo "wrote $out/$1.png (${2}x${3} @${4:-2}x)"
}

shot banner 1280 400
shot pipeline 960 "$(measure "$here/pipeline.html")"
# GitHub wants the social preview at 1280x640 and under 1 MB, so it renders at 1x.
shot social-preview 1280 640 1
