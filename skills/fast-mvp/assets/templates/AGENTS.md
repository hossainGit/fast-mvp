# {{PRODUCT_NAME}}

{{ONE_LINER}}

This file is the single source of truth for every coding agent working here (Claude Code reads it through CLAUDE.md). Keep it short; details live in the docs below.

## Docs — read before changing behavior
- `docs/SPEC.md` — what we're building and what's out of scope
- `docs/FLOWS.md` — use cases (UC-xx), user flow, data flow
- `docs/SRS.md` — requirements (FR-xx / NFR-xx) with acceptance criteria
- `DESIGN.md` — visual language and screen specs (SCR-xx)
- `docs/DECISIONS.md` — decisions made and why
- `.mvp/STATE.md` — current progress and next action

## Stack
Next.js (App Router, TypeScript) · Tailwind + shadcn/ui · Neon Postgres + Drizzle ORM · zod · {{AUTH_OR_NONE}} · Playwright + Vitest · GitHub · Vercel

## Commands
- `npm run dev` — local server on :3000
- `npm run typecheck` · `npm run lint` · `npm test` · `npm run e2e`
- `npm run db:generate` — create a migration from `src/db/schema.ts`
- `npm run db:migrate` — apply migrations (dev branch locally; confirm before production)
- `npm run build` — must pass before any push to main

## Conventions
- Work in vertical slices: one use case at a time, data → server action → UI → tests.
- Test titles start with the requirement they verify: `test("FR-03 …")`.
- Every server action / route handler that touches user data: validate input with zod, check the user is signed in **and owns the record**.
- UI follows `DESIGN.md` tokens and screen specs; every list/page has empty, loading and error states.
- Commit after each slice: `feat(FR-xx): …`, `fix(FR-xx): …`, `docs: …`.
- Update `.mvp/STATE.md` at the end of each slice.

## Hard rules
- Never commit or print secrets. Don't read `.env*`; ask the human to put values there.
- Never edit, skip or weaken a test to make it pass. If a test seems wrong, the requirement is unclear — fix the SRS first.
- Never run a production migration, deploy to production or force-push without explicit approval.
- Don't add features outside `docs/SPEC.md` "In v1". Put ideas in the "Not in v1" list instead.
