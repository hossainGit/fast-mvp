# Phase 6 — Build

Goal: a working app built one user flow at a time, each slice proven by a test that mirrors its acceptance criteria.

## 1. Scaffold (if not done in Phase 5)

```bash
npx create-next-app@latest <slug> --ts --tailwind --eslint --app --src-dir --import-alias "@/*" --use-npm --yes
npx shadcn@latest init -y
npm i drizzle-orm @neondatabase/serverless zod
npm i -D drizzle-kit @playwright/test vitest
npx playwright install chromium
```

Flags change between versions — if one is rejected, check `--help` and adapt rather than retrying blindly. Add scripts: `typecheck` (`tsc --noEmit`), `test` (vitest), `e2e` (playwright test), `db:generate`, `db:migrate`. Keep the names in sync with AGENTS.md and settings.json.

Apply DESIGN.md tokens to `globals.css` / the shadcn theme before building screens, so every screen inherits them.

## 2. Database (Neon)

- Create a Neon project (Neon MCP or `neonctl projects create`, or ask the human to create one in the console and paste the connection string into `.env.local` themselves — you never read `.env*`).
- Use a **dev branch** for local work so production data is never touched by experiments.
- Schema in `src/db/schema.ts` with Drizzle, matching the SRS data model. Migrations with drizzle-kit, committed to git.
- Seed script with realistic data for the demo and for e2e tests.
- If the Neon agent skills are installed, follow them for connection setup and Neon Auth — they're more current than this file.

## 3. Auth (only if SPEC says accounts)

Prefer Neon Auth (it lives next to the data and the Neon skills cover setup). Protect every server action and route handler that touches user data; check ownership (`userId`) on every read and write, not just "is signed in". This is the most common real-world bug in generated apps.

## 4. Vertical slices

Order slices by the core loop: the first slice is the shortest path to the core outcome; then supporting flows; then polish. For each slice:

1. Pick the UC and its FRs from the SRS.
2. Build data → server action (zod-validated, auth-checked) → UI, following the SCR spec in DESIGN.md, including empty/loading/error states.
3. Write tests:
   - Playwright e2e for each acceptance criterion, titled with the FR ID: `test("FR-03 marks a habit done", …)`.
   - Vitest unit tests for any non-trivial logic (streaks, pricing, date math).
4. Run `npm run typecheck && npm run lint && npm test && npm run e2e`. Fix the code until green.
5. Click through the slice yourself with playwright-cli at mobile width; compare against DESIGN.md.
6. Write one plain-language line in STATE.md on how the human can check this slice themselves ("open the app on your phone, add a habit, tap Done — the streak shows 1"). Non-technical founders can't read tests; this is how they stay in the loop.
7. Update STATE.md (slice done, next slice), commit (`feat(FR-03): mark habit done`).

**Never edit, skip or weaken a test to make it pass.** If a test looks wrong, it means the requirement is ambiguous: fix the SRS acceptance criterion first (in Guided mode, ask), then the test. A green suite that lies is worse than a red one.

## 5. Polish pass (after all Must slices)

- Landing page (taste-skill if installed), metadata/title/OG image, favicon, 404 page.
- Empty states and microcopy per DESIGN.md.
- Accessibility sweep: keyboard through the core loop, labels, contrast, focus rings.
- `npm run build` must succeed locally — Vercel will run the same build.

## 6. Check

Run `traceability.py` — all checks now apply, including FR→test. Then Phase 7.
