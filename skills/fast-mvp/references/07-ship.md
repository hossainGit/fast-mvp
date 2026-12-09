# Phase 7 — Ship

Goal: the app is live on Vercel from a GitHub repo, the production database is set up safely, and you've *proven* the live URL works.

## 1. Pre-deploy checks

- `npm run build`, full test suite and `traceability.py` all pass.
- **Security review** — in Claude Code run `/security-review` on the pending changes; otherwise do the same review yourself. Focus on: auth/ownership checks on every server action, secrets in client bundles (`NEXT_PUBLIC_` vars), unvalidated input, injection, open redirects. Fix high/medium findings; list any accepted low ones in LAUNCH.md.
- `git grep` for anything that looks like a key or connection string. `.env*` must be in `.gitignore`.

## 2. Gate 3 (Guided) / confirmation (Autopilot)

Summarize: what will be deployed, repo visibility (private by default), which Neon branch becomes production, and any migration that will run. Ask for a go. Production deploys and migrations are the one place you always confirm, in either mode.

## 3. GitHub

```bash
gh repo create <slug> --private --source . --remote origin --push
```

If `gh` isn't signed in: ask the human to run `gh auth login` (give the steps), or to create an empty repo and paste the URL — then `git remote add origin <url> && git push -u origin main`.

## 4. Vercel

Preferred path — **import from GitHub**, so every push redeploys:

1. Ask the human to open https://vercel.com/new, pick the repo, and click **Deploy** (framework auto-detects as Next.js). Give these steps verbatim; it takes them ~1 minute.
2. Database env vars: either install the **Neon integration** from the Vercel Marketplace on that project (it sets `DATABASE_URL` and can create a Neon branch per preview deploy), or ask them to add `DATABASE_URL` (production branch connection string) under Project → Settings → Environment Variables. Add any auth secrets the same way.
3. Redeploy after env vars are set.

If the Vercel CLI is installed and signed in, you can do it yourself instead: `vercel link`, `vercel env add DATABASE_URL production`, `vercel --prod`. Either way, use the Vercel MCP or `vercel logs` to read build errors rather than guessing.

## 5. Production database

Run migrations against the **production** Neon branch (never the dev branch's URL by mistake — print the host, without credentials, and confirm). Seed only reference data, not demo users, unless the human wants a demo account.

## 6. Live smoke test (the definition of "shipped")

With playwright-cli against the production URL: load the landing page, go through sign-up (if any) and the full core loop, and screenshot the final success state at mobile width. Also check one error path (e.g. empty form submit). If anything fails, read the Vercel runtime logs, fix, push, re-test.

Only after this passes, say the app is live.

## 7. Handoff

Fill `assets/templates/LAUNCH.md` → `docs/LAUNCH.md`:

- Live URL, repo URL, Vercel and Neon project names.
- What's built (FR list) and what's cut (the "Not in v1" list = roadmap).
- How to run locally (3 commands) and how to deploy (push to main).
- **Riskiest assumptions and how to test each with real users this week** — from RESEARCH.md.
- Known limitations and accepted security findings.
- Next 5 steps, ordered.

Update STATE.md (phase = done), commit and push (`docs: launch`). Final message: URL, one sentence on what it does, the single most important next step (usually: put it in front of 5 real users from the target group).
