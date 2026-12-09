# Phase 0 — Intake

Goal: in one exchange, turn a one-line idea into enough decisions to write a spec, and get the person's account setup moving in parallel.

## 1. Restate the idea

One sentence back to them: "So: **[who]** can **[core action]** so that **[outcome]**." If the idea is too vague to fill those three blanks (e.g. "an app for productivity"), that's your first question.

## 2. Ask one batch of questions

Use the AskUserQuestion tool if it exists; otherwise a numbered list. At most 6 questions. **Pre-fill your recommended answer for each**, so they can reply "go with your picks". Always offer "Let AI decide" as an option on every question.

Pick the 6 that matter most for *this* idea from this bank:

| Topic | Question | AI default if "let AI decide" |
|---|---|---|
| Mode | Guided (3 approval stops) or Autopilot? | Guided |
| User | Who is the first user, specifically? | The narrowest group that feels the pain most (e.g. "college students cramming for exams", not "students") |
| Core loop | What's the one thing a user must be able to do in v1? | The shortest action that delivers the promised outcome |
| Accounts | Do users need to sign in? | Yes if data is personal or shared between users; no for single-session tools |
| Data | What does the app store, and is anything shared between users? | Only what the core loop needs |
| Money | Does v1 take payments? | No — add a "Coming soon / join waitlist" instead |
| Platform | Web only, or must it work as a phone app? | Responsive web, mobile-first |
| Look | Pick a vibe: Clean & minimal / Bold & playful / Serious & professional / Dark & techy | Inferred from audience (consumer → playful, B2B → professional) |
| Name | Product name? | Generate 3 short options, pick the best, note alternatives in DECISIONS.md |
| Content | Any existing brand, copy, data or screenshots to reuse? | None — use realistic seed data |

Don't ask about the tech stack — it's fixed by default (see SKILL.md) unless they bring it up.

## 3. Record decisions

Write the answers to `docs/DECISIONS.md` (template in `assets/templates/DECISIONS.md`). For every AI-made decision, add a one-line reason. This file is how the person audits Autopilot later.

## 4. Kick off account setup (send this in the same message)

Tell them what they'll need and that they can do it now while you write docs:

1. **GitHub** account, and the `gh` CLI signed in (`gh auth login`).
2. **Vercel** account (sign up with GitHub — it makes deploys one click).
3. **Neon** account (sign up with GitHub or Google). Free tier is enough.
4. **Node.js 22+** installed (`node -v`).

Then say which of these you'll check automatically in Phase 1 (`scripts/preflight.sh`) so they don't have to verify by hand.

## 5. Move on without waiting where possible

If they've answered the questions but not finished account setup, proceed to Phases 1–5 — none of them need the accounts. Only Phase 6 (database) and Phase 7 (deploy) do.
