---
name: fast-mvp
description: Turn a one-line app idea into a deployed MVP — spec, user research, user flows, SRS, DESIGN.md, a Next.js + Neon build with tests, and a live Vercel deploy from GitHub. Use this whenever someone wants to go from an idea to a working product fast, e.g. "build me an MVP of…", "I have an app idea…", "turn this idea into an app", "ship a prototype of…", "quick MVP", "fast-mvp", or describes a product in a sentence and asks to make it real — even if they don't say "MVP". Also use it to resume a project that has a .mvp/STATE.md file.
---

# fast-mvp

Take a one-line idea to a live URL, with docs a real team would accept, as fast as is honest.

The person invoking this usually wants two things at once: speed, and not ending up with a throwaway mess. Every phase below exists to protect one of those two. If a step isn't serving speed or quality for *this* idea, shrink it — but never skip the gates that catch wrong assumptions (spec approval, look approval, live smoke test), because those are where fast projects die.

## The pipeline

| # | Phase | Output | Reference |
|---|-------|--------|-----------|
| 0 | Intake | Answers or AI-made decisions, mode chosen, account setup started | `references/00-intake.md` |
| 1 | Setup | Project folder, `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, tools installed | `references/01-setup.md` |
| 2 | Spec | `docs/SPEC.md` — problem, user, core loop, in/out of scope | `references/02-spec.md` |
| 3 | Discovery | `docs/RESEARCH.md`, `docs/FLOWS.md` — personas, use cases, user flow, data flow, verified | `references/03-discovery.md` |
| 4 | Requirements | `docs/SRS.md` — FR/NFR with acceptance criteria, data model | `references/04-srs.md` |
| 5 | Design | `DESIGN.md` — tokens, screen inventory mapped to flows, one approved real screen | `references/05-design.md` |
| 6 | Build | Working app, vertical slices, tests per slice | `references/06-build.md` |
| 7 | Ship | Security review, GitHub repo, Vercel deploy, live smoke test, `docs/LAUNCH.md` | `references/07-ship.md` |

Read each phase's reference file when you start that phase, not all at once — they're detailed and you'll do better work with only the current phase in mind. Templates for every document live in `assets/templates/`.

Discovery comes *before* the SRS on purpose: requirements written before you understand users and flows end up describing the founder's first guess, and the design then inherits it.

## Two modes

Ask which mode in Phase 0 (default: **Guided**).

- **Guided** — stop for approval at three gates: after the Spec (Gate 1), after the first real screen (Gate 2), before the production deploy (Gate 3).
- **Autopilot** — make every decision yourself, record each one in `docs/DECISIONS.md` with a one-line reason, and stop only for things only the human can do (sign-ins, payments, DNS, secrets). Still show the Gate 2 screenshot in passing, but don't wait on it.

**Planning only.** If the person asks for just the docs ("plan it first", "no code yet"), run Phases 0–5 and stop after DESIGN.md. Gate 2's real screen then becomes the first step of the build session — record that as the "Next action" in STATE.md. Creating the folder and a local git repo is fine; installs, scaffolding and accounts are not.

"Let AI decide" on individual questions is different from Autopilot: it means *you* answer that question using the defaults in `references/00-intake.md`, then carry on in whichever mode they chose.

## State and resuming

Create `.mvp/STATE.md` from `assets/templates/STATE.md` in Phase 1 and update it at the end of every phase and every build slice. It records: mode, current phase, what's done, open questions, blocked-on-human items, and the next action.

A real MVP build usually outlasts one context window. If you're invoked in a folder that already has `.mvp/STATE.md`, read it first and resume from "Next action" — don't restart the pipeline or re-ask intake questions.

## Traceability — the thread through everything

Every artifact uses stable IDs, so you can prove the UX matches the flows and the app matches the requirements:

- `UC-01` use cases (in `docs/FLOWS.md`)
- `FR-01` / `NFR-01` requirements (in `docs/SRS.md`), each citing the UC(s) it serves
- `SCR-01` screens (in `DESIGN.md`), each listing the FRs it satisfies
- Test titles include the FR they verify, e.g. `test("FR-03 user can mark a habit done", …)`

Run `python3 <skill-dir>/scripts/traceability.py <project-dir>` at the end of Phases 4, 5 and 6. It reports any UC with no FR, any FR with no UC, screen or test, and any screen pointing at a nonexistent FR. Fix gaps by adding the missing piece *or* by cutting the orphaned requirement — a requirement nobody can see or test isn't in the MVP.

## Working with the human

- **Batch questions.** One round of at most 6 questions in Phase 0, each with your recommended answer pre-filled, so "yes to all" is a valid reply. After that, ask only when a wrong guess is expensive to undo.
- **Start account setup early.** At the end of intake, tell the person exactly which accounts and sign-ins they'll need (see `references/00-intake.md`) so those finish while you write docs, instead of blocking the build later.
- **When blocked on them, don't idle.** Give numbered click-by-click steps for what they need to do, mark it in STATE.md under "Blocked on human", and keep working on anything that doesn't depend on it.
- **Report honestly.** Say "the live URL loads and the core flow passed a scripted click-through" only if you ran it. Never describe research you didn't do as research you did — desk research is labeled as desk research, personas as hypotheses.
- **Keep chat short.** Findings go in the docs; chat gets a one-line status per phase plus anything needing a decision.

## Scope discipline

An MVP is **one core loop** done well: the smallest sequence where a user gets the value the idea promises (e.g. "create a habit → check it off → see a streak"). Everything else goes to the "Not in v1" list in SPEC.md.

Soft caps that keep it shippable in a day or two of agent time: ~15 functional requirements, ~8 screens, ~5 data entities. If the idea won't fit, say so at Gate 1 and propose the slice that does. Payments, admin panels, notifications, multi-tenant orgs, i18n and native mobile are out of v1 unless the person says the product makes no sense without them.

## Default stack

Next.js (App Router, TypeScript) · Tailwind + shadcn/ui · Neon Postgres via Drizzle ORM · zod · Neon Auth only if accounts are needed · Playwright for end-to-end tests · GitHub · Vercel. Details and conventions are in `references/06-build.md`. If the person names a different stack, follow theirs and adapt the build/ship references accordingly.

## Safety rails

- Never commit secrets. `.env*` is git-ignored and denied to file reads in `.claude/settings.json`; real values live in Vercel/Neon env settings.
- Ask before installing anything globally or adding plugins/MCP servers to the person's agent config — list what and why, then install on a yes.
- Create the GitHub repo **private** unless told otherwise.
- Never deploy to production, run a destructive migration, or force-push without an explicit go-ahead (Gate 3 in Guided; a direct question in Autopilot).

## Finishing

You're done when: the production URL works, the core flow passed a scripted click-through on that URL, traceability passes, and `docs/LAUNCH.md` exists (URL, what's built, what's cut, riskiest assumptions and how to test them with real users, next steps). End with a short message: the URL, one sentence on what it does, and the single most important next step.
