## What this changes

<!-- One or two sentences. Link the issue if there is one. -->

## Why

<!-- What went wrong in a run, or what was missing. -->

## Checklist

- [ ] `claude plugin validate . --strict` passes
- [ ] `python3 -m unittest discover -s tests -v` passes
- [ ] SKILL.md stays short; phase detail went into `references/`
- [ ] The fix is general, not tuned to one test idea
- [ ] If behavior changed: `version` bumped in `.claude-plugin/plugin.json` and a `CHANGELOG.md` entry added
- [ ] If behavior changed: evals re-run (`claude plugin eval .` from `skills/fast-mvp/`) — results:
