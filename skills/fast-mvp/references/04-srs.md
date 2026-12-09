# Phase 4 — Software Requirements Specification

Goal: a lean SRS (IEEE 830 / ISO 29148 shape, MVP-sized) that an engineer — or an agent in a fresh session — could build from without asking questions.

Fill `assets/templates/SRS.md` → `docs/SRS.md`. Sections:

1. **Purpose & scope** — 3 lines, link to SPEC.md.
2. **Users & roles** — roles and what each may do (this becomes the authorization rules).
3. **Functional requirements** — the heart of it.
4. **Non-functional requirements.**
5. **Data model.**
6. **External interfaces** — auth provider, email, any third-party API. "None" is a fine answer.
7. **Constraints** — the stack, hosting, budget (free tiers).
8. **Out of scope** — copy the "Not in v1" list.

## Writing functional requirements

Format each one like this:

```
### FR-03 Mark a habit done for today  (UC-03) · Must
The signed-in user can mark any of their habits as done for the current day.
Acceptance criteria:
- Given a habit not done today, when the user taps "Done", then it shows as done and today's count increases by 1.
- Given a habit already done today, when the user taps "Undo", then it returns to not done.
- Given another user's habit ID, when a request tries to mark it, then the server rejects it with 403.
```

- One behavior per FR. If you write "and" in the title, it's probably two.
- Every FR cites the UC(s) it serves in the heading — `traceability.py` reads this.
- Priority with MoSCoW: **Must** (the core loop breaks without it), **Should**, **Could**. Only Musts and a few Shoulds get built in v1; Coulds go straight to the cut list. If there are more than ~15 Musts, go back to SPEC.md and cut.
- Acceptance criteria in Given/When/Then. They become the e2e tests in Phase 6, so make them observable from the UI or API, not "the code is clean".
- Include at least one authorization criterion for any FR touching user data.

## Non-functional requirements (keep them testable)

Cover these, briefly, as `NFR-01`…:

- **Performance** — e.g. core pages interactive in < 2.5 s on a mid-range phone over 4G.
- **Security** — auth on every server action that reads or writes user data; input validated with zod on the server; no secrets in client code.
- **Privacy** — what personal data is stored; a delete-my-account path if accounts exist.
- **Accessibility** — WCAG 2.1 AA basics: keyboard reachable, labeled inputs, 4.5:1 contrast, visible focus.
- **Reliability** — friendly error states, no unhandled crashes on bad input.
- **Responsive** — works from 360 px wide to desktop.

## Data model

A table per entity: field, type, required, notes (unique, default, FK). Plus a Mermaid `erDiagram`. Include `id`, `createdAt`, and `userId` on user-owned rows. Keep it to what the Musts need.

## Check

Run `python3 <skill-dir>/scripts/traceability.py <project-dir>`. At this stage only the UC↔FR checks matter (screens and tests come later). Every UC needs at least one FR; every FR needs a UC.

Update STATE.md, commit (`docs: srs`).
