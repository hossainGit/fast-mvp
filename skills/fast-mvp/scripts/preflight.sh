#!/usr/bin/env bash
# fast-mvp preflight: report which tools and sign-ins are ready. Installs nothing.
# Usage: bash preflight.sh
set -u

ok=0; missing=0
row() { printf '%-9s %-16s %s\n' "$1" "$2" "$3"; }
have() { command -v "$1" >/dev/null 2>&1; }
t() { if have timeout; then timeout 15 "$@"; else "$@"; fi; }

echo "fast-mvp preflight"
echo "------------------"

# Node 22+ (taste-skill needs 22; playwright-cli needs 20)
if have node; then
  v=$(node -v | sed 's/^v//'); major=${v%%.*}
  if [ "$major" -ge 22 ]; then row OK node "v$v"; ok=$((ok+1))
  else row OLD node "v$v — install Node 22+ (https://nodejs.org or 'nvm install 22')"; missing=$((missing+1)); fi
else row MISSING node "install Node 22+ from https://nodejs.org"; missing=$((missing+1)); fi

if have npm; then row OK npm "$(npm -v)"; ok=$((ok+1)); else row MISSING npm "comes with Node"; missing=$((missing+1)); fi
if have git; then row OK git "$(git --version | awk '{print $3}')"; ok=$((ok+1)); else row MISSING git "https://git-scm.com/downloads"; missing=$((missing+1)); fi

# GitHub CLI + auth
if have gh; then
  if t gh auth status >/dev/null 2>&1; then row OK gh "signed in"; ok=$((ok+1))
  else row SIGN-IN gh "human runs: gh auth login"; missing=$((missing+1)); fi
else row MISSING gh "https://cli.github.com, then: gh auth login"; missing=$((missing+1)); fi

# Vercel CLI + auth
if have vercel; then
  if who=$(t vercel whoami 2>/dev/null) && [ -n "$who" ]; then row OK vercel "signed in as $who"; ok=$((ok+1))
  else row SIGN-IN vercel "human runs: vercel login (or deploy via vercel.com/new)"; missing=$((missing+1)); fi
else row MISSING vercel "npm i -g vercel  (optional: can deploy from vercel.com/new instead)"; missing=$((missing+1)); fi

# Neon CLI
neon_bin=""
for b in neon neonctl; do if have "$b"; then neon_bin=$b; break; fi; done
if [ -n "$neon_bin" ]; then
  if t "$neon_bin" me >/dev/null 2>&1; then row OK neon "signed in ($neon_bin)"; ok=$((ok+1))
  else row SIGN-IN neon "human runs: $neon_bin auth  (or npx neonctl@latest init)"; missing=$((missing+1)); fi
else row MISSING neon "npx neonctl@latest init  (installs skills + MCP, signs in)"; missing=$((missing+1)); fi

# playwright-cli
if have playwright-cli; then row OK playwright "playwright-cli found"; ok=$((ok+1))
else row MISSING playwright "npm install -g @playwright/cli@latest && playwright-cli install --skills"; missing=$((missing+1)); fi

# Chrome/Chromium (taste-skill's checker and screenshots).
# Look on PATH first, then in the default install folders: on macOS and Windows (Git Bash or WSL)
# browsers are installed outside PATH, and reporting them missing would send people to reinstall.
chrome=""
for b in google-chrome google-chrome-stable chromium chromium-browser microsoft-edge; do if have "$b"; then chrome=$b; break; fi; done
if [ -z "$chrome" ]; then
  for p in \
    "/Applications/Google Chrome.app" "/Applications/Chromium.app" "/Applications/Microsoft Edge.app" \
    "/c/Program Files/Google/Chrome/Application/chrome.exe" \
    "/c/Program Files (x86)/Google/Chrome/Application/chrome.exe" \
    "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe" \
    "/mnt/c/Program Files (x86)/Google/Chrome/Application/chrome.exe" \
    "${PROGRAMFILES:-}/Google/Chrome/Application/chrome.exe" \
    "${LOCALAPPDATA:-}/Google/Chrome/Application/chrome.exe" \
    "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" \
    "/c/Program Files/Microsoft/Edge/Application/msedge.exe" \
    "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; do
    case "$p" in /Google/*) continue ;; esac   # PROGRAMFILES / LOCALAPPDATA unset
    if [ -e "$p" ]; then chrome=$p; break; fi
  done
fi
if [ -n "$chrome" ] || [ -n "${CHROME_PATH:-}" ]; then row OK browser "${chrome:-$CHROME_PATH}"; ok=$((ok+1))
else row MISSING browser "install Chrome, or: npx playwright install chromium (then set CHROME_PATH for taste-skill)"; missing=$((missing+1)); fi

# Inside a git repo? Secrets ignored?
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  if git check-ignore -q .env.local 2>/dev/null; then row OK gitignore ".env* is ignored"; ok=$((ok+1))
  else row WARN gitignore "add '.env*' to .gitignore before writing any secrets"; fi
fi

echo "------------------"
echo "ready: $ok  needs attention: $missing"
echo "Doc phases (spec, research, SRS, design) need none of the above; database and deploy phases do."
exit 0
