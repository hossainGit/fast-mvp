# Contributing to fast-mvp

Thanks for helping. The most useful contribution right now is a report from a real run: what idea you gave it, which agent you used, where it went well, and where a reference was wrong, vague or out of date.

## Reporting a problem

[Open a bug report](https://github.com/HossainGit/fast-mvp/issues/new?template=bug_report.yml). Include the phase it happened in and, if you can, the relevant part of your project's `.mvp/STATE.md`. Never paste `.env` files, connection strings or keys.

## How the skill is organized

| Path | What it is | When it's loaded |
|---|---|---|
| `skills/fast-mvp/SKILL.md` | The pipeline, modes, state, traceability, scope and safety rails | Every invocation |
| `skills/fast-mvp/references/0N-*.md` | Detailed guide for one phase | Only when that phase starts |
| `skills/fast-mvp/assets/templates/` | Starting point for each generated document | When that document is written |
| `skills/fast-mvp/scripts/` | `preflight.sh` and `traceability.py` | Run by the agent |
| `skills/fast-mvp/evals/` | Test cases for `claude plugin eval` | Only when you run evals |

## Editing guidelines

- **Keep SKILL.md short.** It's loaded every time the skill runs, so every line costs context. Phase detail belongs in `references/`.
- **Explain why instead of shouting.** Models follow a reason better than an all-caps MUST. "Discovery comes before the SRS because…" beats "ALWAYS do discovery first".
- **Fix things in general terms.** If a run on a recipe app went wrong, fix the rule so it holds for every idea, not just recipes.
- **Keep the design decisions** listed below unless an issue discussion agrees to change them.
- **Scripts stay dependency-free.** `traceability.py` uses only the Python standard library; `preflight.sh` only reads and never installs or signs in.

### Design decisions to keep

- Discovery comes before the SRS.
- Research is honest: desk research is labeled as such, personas are hypotheses.
- "Shipped" means the live URL passed a scripted click-through.
- Tests are never edited or skipped to make them pass.
- Accounts are requested at intake, not mid-build.
- Scope caps: about 15 requirements, 8 screens, 5 entities.
- AGENTS.md is the single source of truth; CLAUDE.md imports it.
- `.mvp/STATE.md` makes runs resumable.
- Safety rails: no `.env*` reads, private repo by default, confirmation for production deploys, migrations and force-pushes.

## Checks to run before a pull request

From the repo root:

```bash
claude plugin validate . --strict
python3 -m unittest discover -s tests -v
bash skills/fast-mvp/scripts/preflight.sh
```

CI runs the same checks on every pull request.

If you changed how the skill behaves, also run the evals (these are billed model runs):

```bash
cd skills/fast-mvp
claude plugin eval . --allow-tools Write,Edit,Bash
```

## Releasing

1. Bump `version` in `.claude-plugin/plugin.json`.
2. Add an entry to `CHANGELOG.md`.
3. Tag the release: `git tag v0.x.y && git push --tags`, then publish it on GitHub.

## README images

The banner, pipeline diagram and social preview are rendered from HTML in `.github/assets/src/`. Edit the HTML, then run `bash .github/assets/src/render.sh` (needs Chrome).
