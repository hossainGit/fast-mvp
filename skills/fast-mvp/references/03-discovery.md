# Phase 3 — Discovery: research, flows, use cases

Goal: understand who uses this and how, well enough that the SRS and design are derived rather than guessed — and be honest about what is evidence versus assumption.

## 1. Desk research → `docs/RESEARCH.md`

You can't interview real users, so don't pretend to. Do fast desk research with web search, if available (budget ~6–10 searches):

- **Alternatives** — 3–5 existing products or workarounds (including spreadsheets, WhatsApp groups, paper). For each: what it does well, what users complain about. App store reviews, Reddit and G2/Capterra reviews are the best complaint sources.
- **Patterns** — what the good alternatives agree on (users expect these; don't reinvent) and what they all get wrong (your opening).
- **Domain facts** — rules, terms or constraints you must get right (laws like anti-spam or SMS registration rules, platform limits like iPhone web push).
- **Service limits & costs** — the free-tier limits and terms of every service the plan depends on (Vercel, Neon, any email/SMS provider). Some free tiers forbid commercial use or cap volume; the founder needs to know before real customers arrive. Put real numbers and links here and carry them into SRS constraints and LAUNCH.md.

Cite sources inline as links. If web search isn't available, say so at the top of the file and base this section on general knowledge, labeled as such.

Then:

- **Proto-personas (1–2)** — name, context, goal, frustration, the moment they'd reach for this app. Label the section *"Hypotheses — not validated with real users."*
- **Jobs to be done** — "When [situation], I want to [motivation], so I can [outcome]." 2–4 of them.
- **Riskiest assumptions** — top 3, each with a cheap way to test it after launch (e.g. "5 user interviews", "landing page sign-up rate", "watch 3 people try the core loop"). This goes into LAUNCH.md later.
- **Interview script** — 5–7 open questions per persona that test those assumptions (ask about past behavior — "tell me about the last time you…" — not hypotheticals like "would you use…"). Add one line on what answer would change the plan. This turns the hypotheses into something the founder can check this week.

## 2. Use cases → `docs/FLOWS.md`

List use cases as `UC-01`, `UC-02`… Each: actor, goal, preconditions, main steps, the one or two most likely alternate/error paths, postcondition. Keep to the core loop plus the minimum around it (sign-up/sign-in if accounts exist, empty first-run state). 4–8 use cases is typical.

## 3. User flow

A Mermaid flowchart of the whole app from first visit to the core outcome, including decision points (signed in? has data?) and error exits. Label each step with the UC it belongs to. Example shape:

```mermaid
flowchart TD
  A[Landing] -->|Get started| B{Signed in?}
  B -- no --> C[Sign up · UC-01]
  B -- yes --> D[Dashboard]
  C --> D
  D -->|empty| E[Create first habit · UC-02]
  D --> F[Check off today · UC-03]
  F --> G[See streak · UC-04]
```

## 4. Data flow

A second Mermaid diagram: browser → Next.js server action / route → validation → DB, and back. Show which entities are read/written per use case and where auth is checked. Then a short entity list (name, key fields, relationships) — the SRS data model expands this.

## 5. Verify (don't skip — this is where flows usually break)

Walk through these checks and write the results at the bottom of FLOWS.md under **Verification**:

1. **Persona walk-through** — for each persona, trace the user flow from landing to the success metric. Every step must exist in the diagram. Note any dead end.
2. **Data completeness** — every piece of data a screen shows has a step that creates it; every entity has a create and a read path in some UC.
3. **Empty & error states** — first-run (no data), network/validation error, unauthorized access. Each has a defined outcome.
4. **Core-loop length** — count steps from landing to first value. If it's more than ~5 interactions, simplify (defaults, skipping optional fields, sample data).
5. **Coverage** — every "In v1" item in SPEC.md maps to at least one UC; every UC maps to something in SPEC.md. Anything else is scope creep: cut it or add it to the spec deliberately.

Fix what the checks find, update the diagrams, then update STATE.md and commit (`docs: research and flows`).
