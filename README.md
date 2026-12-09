<div align="center">

<img src=".github/assets/banner.png" alt="fast-mvp: type one line, get a live MVP" width="100%">

<br>

**From a one-line idea to a deployed app, with the docs a real team would accept.**

[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FHossainGit%2Ffast-mvp%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&prefix=v&label=version&style=flat-square&color=B9FF3F&labelColor=0C0D10)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-B9FF3F?style=flat-square&labelColor=0C0D10)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-B9FF3F?style=flat-square&labelColor=0C0D10&logo=claude&logoColor=white)](#install)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-B9FF3F?style=flat-square&labelColor=0C0D10)](#install)
[![Checks](https://img.shields.io/github/actions/workflow/status/HossainGit/fast-mvp/ci.yml?branch=main&label=checks&style=flat-square&labelColor=0C0D10)](https://github.com/HossainGit/fast-mvp/actions/workflows/ci.yml)
[![GitHub stars](https://img.shields.io/github/stars/HossainGit/fast-mvp?style=flat-square&color=B9FF3F&labelColor=0C0D10&logo=github)](https://github.com/HossainGit/fast-mvp/stargazers)

[Install](#install) · [How it works](#how-it-works) · [What you get](#what-you-get) · [Modes](#three-ways-to-run-it) · [FAQ](#faq)

</div>

<br>

```text
/fast-mvp a habit tracker for college students cramming for exams
```

Ask a coding agent to "build me an app" and you usually get one of two things: a pile of code with no plan behind it, or a 70-requirement PRD that never ships.

**fast-mvp** takes the path between them. It asks you a few sharp questions, writes a one-page spec with a cut list, does desk research, maps the user flows, writes an SRS, designs the screens, builds a Next.js + Neon app in tested slices, deploys it to Vercel, and then clicks through the live URL to prove it works.

It's a plain `SKILL.md` with eight phase guides, so it runs in Claude Code, Codex, Cursor and any other agent that reads agent skills.

<!--
  DEMO: drop a 30–60 s sped-up screen recording here, then uncomment:
  <p align="center"><img src=".github/assets/demo.gif" alt="fast-mvp going from a one-line idea to a live URL" width="100%"></p>
-->

## Why fast-mvp

Same prompts, same model, run with and without the skill:

| | With fast-mvp | Plain agent |
|---|:---:|:---:|
| Checks passed (25 across both runs) | **24 / 25** (96%) | 14 / 25 (56%) |
| Functional requirements written | **15 and 15** | 40 and 71 |
| Given/When/Then criteria on every requirement | ✅ | ❌ |
| Use cases → requirements → screens traced | ✅ | ❌ |
| Resumable from a state file in a new session | ✅ | ❌ |

<sub>Two prompts: a habit tracker on Autopilot, and a restaurant-specials app for a non-technical founder. Both stopped after the design docs (phases 0–5) and were graded by the cases in <a href="skills/fast-mvp/evals">skills/fast-mvp/evals</a>. Measured on v0.1. Fewer requirements is the point: 71 requirements is a roadmap, not an MVP.</sub>

## Install

### Claude Code

```text
/plugin marketplace add HossainGit/fast-mvp
/plugin install fast-mvp@fast-mvp
```

Then type `/fast-mvp:fast-mvp <your idea>`, or just describe your idea. The skill picks it up on its own.

### Codex, Cursor, Copilot and other agents

```bash
npx skills add HossainGit/fast-mvp
```

### What you need

- Node.js 22+, git, Python 3, and bash (Git Bash on Windows)
- Chrome or Chromium, for screenshots and the live smoke test
- Free GitHub, Vercel and Neon accounts. They're only needed from the build phase on, so you can sign up while it writes the docs.

## Try it

```text
/fast-mvp a habit tracker for college students cramming for exams
```

```text
I have an app idea: small restaurants post their daily specials and their regulars
get notified. I'm not technical, so make the decisions for me.
```

```text
/fast-mvp a shared grocery list for roommates. Plan it first, no code yet.
```

## How it works

<p align="center">
  <img src=".github/assets/pipeline.png" alt="The eight phases: Intake, Setup, Spec (gate 1), Discovery, Requirements, Design (gate 2), Build, Ship (gate 3). Every requirement is traced from use case to requirement to screen to test." width="100%">
</p>

<details>
<summary>The same pipeline as text</summary>

<br>

| # | Phase | What happens | Output |
|---|---|---|---|
| 0 | Intake | Up to 6 questions with recommended answers pre-filled, or "let AI decide" | `docs/DECISIONS.md` |
| 1 | Setup | Read-only preflight check, agent rules, safe permissions, tools installed with your OK | `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.mvp/STATE.md` |
| 2 | Spec | One page: user, core loop, success metric, "Not in v1" list. **Gate 1** | `docs/SPEC.md` |
| 3 | Discovery | Desk research, personas labeled as hypotheses, use cases, Mermaid user and data flows, a verification pass | `docs/RESEARCH.md`, `docs/FLOWS.md` |
| 4 | Requirements | FR and NFR with Given/When/Then acceptance criteria, data model | `docs/SRS.md` |
| 5 | Design | Tokens, a screen inventory derived from the flows, one real screen built and screenshotted. **Gate 2** | `DESIGN.md` |
| 6 | Build | Vertical slices; every slice gets e2e tests named after its requirement | `src/`, `e2e/` |
| 7 | Ship | Security review, private GitHub repo, Vercel deploy, scripted click-through of the live URL. **Gate 3** | `docs/LAUNCH.md` |

</details>

Discovery runs before the SRS on purpose. Requirements written before anyone looks at users and flows end up describing the founder's first guess, and the design inherits it.

## Three ways to run it

| Mode | What it does | Stops for you at |
|---|---|---|
| **Guided** (default) | Runs the whole pipeline and checks with you at three gates | Spec, first real screen, production deploy |
| **Autopilot** | Makes every call itself and logs each one, with a reason, in `docs/DECISIONS.md` | Sign-ins and the production deploy only |
| **Planning only** | Phases 0–5. Docs only: no installs, no scaffolding, no accounts | Gate 1 in Guided |

Say which one you want in your prompt ("autopilot", "plan it first, no code yet") or answer the intake question. "Let AI decide" also works on any single intake question: the agent answers that one with a sensible default and records why.

## What you get

```text
your-app/
├── AGENTS.md                  rules for every agent: stack, commands, conventions, hard rules
├── CLAUDE.md                  @AGENTS.md, plus Claude-only notes
├── DESIGN.md                  tokens and screen specs (SCR-01 …), each mapped to requirements
├── .claude/settings.json      routine commands allowed, push and deploy ask first, .env* denied
├── .mvp/STATE.md              phase, progress, what's blocked on you, next action
├── docs/
│   ├── DECISIONS.md           every decision and why: your audit trail for Autopilot
│   ├── SPEC.md                one page: user, core loop, in and not in v1
│   ├── RESEARCH.md            alternatives, complaints, free-tier limits, personas, interview script
│   ├── FLOWS.md               use cases (UC-01 …), user flow and data flow in Mermaid, verification
│   ├── SRS.md                 FR and NFR with Given/When/Then criteria, data model, ER diagram
│   └── LAUNCH.md              live URL, what's built, roadmap, assumptions to test this week
├── src/                       Next.js app
└── e2e/                       Playwright tests, one or more per requirement: test("FR-03 …")
```

## Traceability, checked by a script

Every document uses stable IDs, and they link up:

```text
UC-03 Check off today                          docs/FLOWS.md
  └── FR-03 Mark a habit done (UC-03) · Must   docs/SRS.md
        └── SCR-02 Dashboard · Satisfies: FR-03  DESIGN.md
              └── test("FR-03 marks a habit done", …)   e2e/habits.spec.ts
```

The agent runs [`traceability.py`](skills/fast-mvp/scripts/traceability.py) at the end of phases 4, 5 and 6. It fails when a use case has no requirement, a requirement has no use case, screen or test, or a screen cites a requirement that doesn't exist. Gaps get fixed by adding the missing piece or by cutting the requirement: if nobody can see it or test it, it isn't in the MVP.

You can run it on any project that follows the conventions. It uses only the Python standard library:

```bash
python3 skills/fast-mvp/scripts/traceability.py path/to/your-app
```

## Honest by design

- **Research says what it is.** An AI can't interview your users. Desk research is labeled as desk research, personas are marked as hypotheses, and `LAUNCH.md` hands you an interview script and the three riskiest assumptions to test this week.
- **"Shipped" means the live URL works.** The run ends with a scripted click-through of the core flow on the production URL. Tests passing on a laptop doesn't count.
- **Tests are never edited to pass.** A test that looks wrong means the requirement was unclear, so the agent fixes the SRS first and the test second.
- **Small on purpose.** About 15 requirements, 8 screens and 5 data entities. Payments, admin panels, notifications, i18n and native mobile go on the roadmap unless the product makes no sense without them.
- **Safe defaults.** `.env*` files are git-ignored and denied to the agent, the GitHub repo is created private, and production deploys, migrations and force-pushes always ask first.

## The stack

![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![shadcn/ui](https://img.shields.io/badge/shadcn%2Fui-000000?style=flat-square&logo=shadcnui&logoColor=white)
![Neon](https://img.shields.io/badge/Neon_Postgres-00E599?style=flat-square)
![Drizzle](https://img.shields.io/badge/Drizzle_ORM-C5F74F?style=flat-square&logo=drizzle&logoColor=black)
![Zod](https://img.shields.io/badge/zod-3E67B1?style=flat-square&logo=zod&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)

Next.js (App Router, TypeScript), Tailwind and shadcn/ui, Neon Postgres with Drizzle, zod, Neon Auth when the product needs accounts, Playwright and Vitest, GitHub and Vercel. Name a different stack in your prompt and it follows yours.

**Tools it can set up for you.** It lists them with a reason for each and installs only after you say yes:

- [taste-skill](https://github.com/Leonxlnx/taste-skill) for the landing page and visual direction
- [playwright-cli](https://github.com/microsoft/playwright-cli) to click through the app and take screenshots
- [Neon](https://neon.com/docs/get-started/with-an-agent) skills and MCP for the database, branches and auth
- [Vercel MCP](https://vercel.com/docs/mcp/vercel-mcp) for deployments and logs
- [GitHub CLI](https://cli.github.com) to create the repo and push
- [Claude Code security review](https://github.com/anthropics/claude-code-security-review): `/security-review` before deploy, plus an optional PR action

## Picking up where it left off

A real build outlasts one context window. fast-mvp updates `.mvp/STATE.md` after every phase and every build slice: mode, current phase, what's done, what's blocked on you, and the next action. Invoke the skill in a folder that has one and it resumes from "Next action" without re-asking the intake questions.

Each build slice also gets one plain-English line on how you can check it yourself ("open the app on your phone, add a habit, tap Done: the streak shows 1"), so you can follow along without reading tests.

## FAQ

<details>
<summary><b>Does it cost anything?</b></summary>
<br>
The skill is free and MIT-licensed. The default stack fits in the free tiers of GitHub, Vercel and Neon, and the research phase writes down the limits and terms of every service your app depends on, so you know before real users arrive. You pay for your coding agent as usual.
</details>

<details>
<summary><b>Can I use a different stack?</b></summary>
<br>
Yes. Name it in your prompt ("…in SvelteKit with Supabase") and the agent adapts the build and ship phases. The planning phases are stack-agnostic.
</details>

<details>
<summary><b>I only want the docs. Can it stop before code?</b></summary>
<br>
Say "plan it first" or "no code yet". You get the spec, research, flows, SRS and DESIGN.md, nothing gets installed, and STATE.md records the first build step for when you're ready.
</details>

<details>
<summary><b>Will it touch my accounts without asking?</b></summary>
<br>
No. The preflight check only reads whether your CLIs are signed in. Installs, plugins, MCP servers, creating the repo, pushing, production deploys and migrations all ask first, and sign-ins are always yours to do.
</details>

<details>
<summary><b>How big an app can it build?</b></summary>
<br>
One core loop, done well: roughly 15 requirements, 8 screens and 5 data entities, which fits in a day or two of agent time. If your idea doesn't fit, it says so at Gate 1 and proposes the slice that does.
</details>

<details>
<summary><b>Does it work on Windows?</b></summary>
<br>
Yes. The two helper scripts need bash and Python 3; bash comes with Git for Windows.
</details>

<details>
<summary><b>How is this different from asking my agent for a PRD?</b></summary>
<br>
A PRD stops at the document. fast-mvp keeps going to a deployed app, and every requirement is tied to a use case before it's written and to a screen and a test after. The cut list matters as much as the build list.
</details>

## Status and roadmap

v0.2 is the first public release. The planning phases (0–5) are covered by evals. The build and ship phases (6–7) follow the same detailed references but haven't had a recorded end-to-end run yet. That run is the next milestone. If you take an idea all the way to a live URL, please [share what you built](https://github.com/HossainGit/fast-mvp/issues/new?template=showcase.yml) or [report what broke](https://github.com/HossainGit/fast-mvp/issues/new?template=bug_report.yml).

- [ ] A recorded run from idea to live URL, published in `examples/`
- [ ] Re-run the planning evals on v0.2 and add an eval for the build phase
- [ ] A shorter `/mvp` command for Claude Code
- [ ] Sharper triggering: fire on "I have an app idea…", stay out of "add a feature to my existing app"

## Repo layout

```text
fast-mvp/
├── .claude-plugin/          plugin.json and marketplace.json (this repo is its own marketplace)
├── skills/fast-mvp/
│   ├── SKILL.md             the pipeline, modes, state, traceability, scope, safety rails
│   ├── references/          one guide per phase, 00-intake.md … 07-ship.md, read one at a time
│   ├── assets/templates/    AGENTS, CLAUDE, settings.json, STATE, SPEC, RESEARCH, FLOWS, SRS, DESIGN, LAUNCH …
│   ├── scripts/             preflight.sh (read-only tool check), traceability.py (ID checker)
│   └── evals/               test cases for `claude plugin eval`
└── tests/                   unit tests and sample projects for traceability.py
```

## Contributing

Issues and pull requests are welcome, especially reports from real runs. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; it covers how the skill is organized and the checks to run before you open a PR.

## Star history

<a href="https://star-history.com/#HossainGit/fast-mvp&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=HossainGit/fast-mvp&type=Date&theme=dark">
    <img alt="Star history chart for fast-mvp" src="https://api.star-history.com/svg?repos=HossainGit/fast-mvp&type=Date" width="600">
  </picture>
</a>

## License

[MIT](LICENSE) © 2026 Md Mochaddec Hossain

<div align="center">
<br>
<sub>If fast-mvp got your idea live, a ⭐ helps the next builder find it.</sub>
</div>
