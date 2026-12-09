# Phase 5 — UX/UI design and DESIGN.md

Goal: every screen and element is planned from the user flow, the visual language is written down so every later screen matches, and the human has seen and approved a real screen before you build the rest.

## 1. Screen inventory (derived, not invented)

Go through the user flow in FLOWS.md step by step. Each node that shows something to the user becomes a screen or a state of one. Give each an ID `SCR-01`… In DESIGN.md, for each screen:

- **Purpose** — one line. **Reached from / leads to** — screen IDs.
- **Satisfies** — the FR IDs it implements (traceability reads this line: `Satisfies: FR-02, FR-03`).
- **Elements** — in visual order: headings, cards, lists, forms (each field: label, type, validation, placeholder), buttons (label, primary/secondary, what happens), navigation.
- **States** — empty (first run, with a helpful call to action), loading (skeletons, not spinners, for lists), error (what went wrong and what to do), success. Define the ones that apply and say "n/a" with a reason for the rest — a confirmation page has no empty state, and an email has no loading state but does need "images off" and "dark mode" variants.
- **Microcopy** — the real words: button labels, empty-state text, error messages. Avoid "Submit", "Error occurred".

Then check: every FR appears on at least one screen; every flow step lands on a screen; the core loop takes the fewest possible taps.

## 2. Visual language

Fill the token sections of `assets/templates/DESIGN.md`:

- **Direction** — 2–3 sentences from the chosen vibe and audience, plus 2 adjectives it must *not* feel like.
- **Color** — background, surface, text, muted, primary, primary-foreground, border, success, warning, danger — as CSS variables compatible with shadcn/ui. Check text/background pairs meet 4.5:1.
- **Typography** — one or two families (from Google Fonts via `next/font`), a type scale, weights.
- **Spacing, radius, shadow** — a small scale; when to use each.
- **Components** — which shadcn/ui components are used, and any custom variants.
- **Motion** — durations and what animates (keep it subtle; respect `prefers-reduced-motion`).
- **Do / Don't** — 5 short rules that keep later screens consistent (e.g. "one primary button per screen").

If taste-skill (`design-taste-frontend`) is installed, use it for the **landing page** and to sharpen the visual direction — it's built for marketing pages. App screens follow DESIGN.md with shadcn/ui so they stay consistent and accessible.

## 3. Show a real screen (Gate 2)

Don't ask for approval on a description — people can't judge a palette from hex codes. Instead:

1. Scaffold the app (Phase 6 step 1 — it's fine to pull that forward) and build the **core-loop screen** with seed data, plus the landing hero if there's a landing page. Static data is fine; no DB needed yet.
2. Run it and screenshot it at 390 px and 1280 px wide with playwright-cli (`playwright-cli open http://localhost:3000`, then `playwright-cli screenshot --filename=...`). Fall back to `npx playwright screenshot` if the CLI isn't installed.
3. Show the screenshots. **Guided:** "Does this look right? Say what to change, or 'go'." Wait. **Autopilot:** show them and continue.

If they want changes, update DESIGN.md first, then the screen — the doc is the source of truth for everything you build after.

## 4. Check

Run `traceability.py` — now FR→screen checks apply. Update STATE.md, commit (`docs: design`).
