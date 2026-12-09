# Changelog

All notable changes to fast-mvp. The version lives in `.claude-plugin/plugin.json`; bump it with every release.

## [0.2.1] - 2026-12-09

### Fixed
- `preflight.sh` finds Chrome, Chromium or Edge in their default install folders on macOS and Windows (Git Bash and WSL), instead of reporting the browser missing when it isn't on PATH.
- `traceability.py` always writes UTF-8, so its em dashes and middle dots no longer show up as `�` when an agent reads the output on Windows.

## [0.2.0] - 2026-12-09

First public release.

### Skill
- **Planning-only mode.** Asking for "just the docs" runs phases 0–5 and stops after DESIGN.md, with the first build step recorded in STATE.md. No installs, scaffolding or accounts.
- `preflight.sh` is documented as read-only, so agents no longer skip it when told not to touch accounts.
- Screens define only the states that apply and mark the rest "n/a" with a reason.
- Research covers free-tier limits and costs of every service the plan depends on, and adds an interview script per persona.
- Every build slice gets a plain-English "how you can check it" line in STATE.md.

### Repo
- README with install steps for Claude Code and other agents, a pipeline diagram and FAQ.
- Unit tests and sample projects for `traceability.py` (`tests/`).
- CI: JSON checks, unit tests, shell syntax, a preflight run and `claude plugin validate --strict`.
- Issue templates (bug, idea, showcase), PR template, contributing guide, security policy and code of conduct.

## [0.1.0]

Not publicly released.

- 8-phase pipeline: intake, setup, spec, discovery, requirements, design, build, ship, with three approval gates.
- Guided and Autopilot modes; resumable runs through `.mvp/STATE.md`.
- Templates for AGENTS.md, CLAUDE.md, settings.json, STATE, DECISIONS, SPEC, RESEARCH, FLOWS, SRS, DESIGN, LAUNCH and an optional security-review workflow.
- `traceability.py` (UC ↔ FR ↔ SCR ↔ test checker) and `preflight.sh` (read-only tool check).
- Two eval cases. Planning phases scored 24/25 with the skill and 14/25 without.
