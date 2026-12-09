# Phase 1 — Setup

Goal: a project folder any coding agent can pick up, with rules written down and tools ready.

## 1. Preflight

Run `bash <skill-dir>/scripts/preflight.sh`. It checks Node, npm, git, `gh` (and whether it's signed in), the Vercel CLI, the Neon CLI and `playwright-cli`, and prints a fix command for anything missing. It never installs anything and never changes any account: the sign-in checks (`gh auth status`, `vercel whoami`, `neon me`) only read whether a local CLI is already signed in. So it's safe to run even when the person said "don't touch accounts" — and knowing what's missing early is the point of running it in Phase 1.

Anything missing that *you* can install (CLIs via npm) — list it and ask once, then install. Anything that needs the human (sign-ins) — add to "Blocked on human" in STATE.md and keep going.

## 2. Create the project

```
<slug>/
├── AGENTS.md            # the rules, for every agent (Codex, Cursor, Claude Code…)
├── CLAUDE.md            # one line: @AGENTS.md  (+ Claude-only notes)
├── DESIGN.md            # Phase 5
├── .claude/settings.json
├── .mvp/STATE.md
└── docs/  DECISIONS.md SPEC.md RESEARCH.md FLOWS.md SRS.md LAUNCH.md
```

`git init` right away and commit after each phase — cheap insurance and a readable history.

Don't scaffold Next.js yet (Phase 6); `create-next-app` wants an empty-ish folder, so create the app in the project root first in Phase 6 and then move docs in, or scaffold with `--yes` into the existing folder if it accepts it. Choose whichever works and note it in STATE.md.

## 3. AGENTS.md and CLAUDE.md

Fill `assets/templates/AGENTS.md`. It holds: what the product is (2 lines), where the docs are, the stack, the commands (dev, test, e2e, lint, typecheck, db migrate), conventions (IDs in test names, slices, commits), and hard rules (no secrets, don't edit tests to make them pass, ask before destructive DB ops).

`CLAUDE.md` is just `@AGENTS.md` plus anything Claude-specific. One source of truth means the rules can't drift between agents. Keep AGENTS.md under ~120 lines — it's loaded on every turn, so every line costs context forever.

## 4. .claude/settings.json

Copy `assets/templates/settings.json`. It allows the routine commands (npm scripts, git status/diff/add/commit, playwright-cli) so the build doesn't stall on prompts, asks before `git push`, deploys and installs, and denies reading `.env*` and destructive commands. Adjust the npm script names if you change them.

## 5. Install the toolchain (ask first, once)

Show this list with one line each on why, then install on a yes. Prefer project scope where the tool supports it.

| Tool | Why | Install |
|---|---|---|
| **taste-skill** (design-taste-frontend) | Distinctive landing page and visual direction instead of generic AI UI | Claude Code: `/plugin marketplace add Leonxlnx/taste-skill` then `/plugin install taste-skill@taste-skill`. Codex: `codex plugin marketplace add Leonxlnx/taste-skill` then `codex plugin add taste-skill@taste-skill`. Other agents: `npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend`. Needs Node 22+ and Chrome/Chromium. |
| **playwright-cli** | Lets you open the app, click through flows and take screenshots token-efficiently | `npm install -g @playwright/cli@latest` then `playwright-cli install --skills` |
| **Neon** skills + MCP | Correct Neon/Drizzle/auth setup, create DB and branches from the agent | `npx neonctl@latest init` (interactive; signs in) — or `neon skills -y --agent <agent>` and `neon mcp -y --agent <agent>` |
| **Vercel** MCP | Inspect deployments, read build/runtime logs | Claude Code: `claude mcp add --transport http vercel https://mcp.vercel.com` then `/mcp` to sign in. Others: `npx add-mcp https://mcp.vercel.com`. Also `npm i -g vercel` for the CLI. |
| **GitHub** CLI | Create repo, push, open PRs | `gh` (https://cli.github.com), then `gh auth login` |
| **Security review** | Catch vulnerabilities before deploy | Built into Claude Code as `/security-review`. Optional CI: `.github/workflows/security.yml` from `assets/templates/security-review.yml` (needs a `CLAUDE_API_KEY` repo secret; only run on trusted PRs). |

After installing plugins or MCP servers, the agent usually needs a reload (`/reload-plugins` in Claude Code, or a new session). Say so, note it in STATE.md, and continue with doc phases — they don't need the new tools.

If an install fails, don't loop on it: record it, use the fallback (e.g. `npx playwright` instead of the global CLI, Vercel dashboard instead of MCP), and move on.

## 6. STATE.md

Create `.mvp/STATE.md` from the template. Set mode, phase = 2, next action = "write SPEC.md".
