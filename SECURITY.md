# Security policy

fast-mvp is a set of instructions, templates and two small scripts that a coding agent follows. It doesn't run a service, but it does shape what an agent is allowed to do in your project: which commands it may run, which files it may read, and when it must ask first.

## What counts as a security issue here

- A template or reference that leads an agent to expose secrets, for example reading `.env*` files, printing keys, or putting secrets in client code or `NEXT_PUBLIC_` variables.
- A gap in `assets/templates/settings.json` that lets a destructive or outward-facing command run without asking.
- Guidance that skips authorization or ownership checks in generated apps.
- A way for a script (`preflight.sh`, `traceability.py`) to change state or run untrusted input.

## Reporting

Please report privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability**. Don't open a public issue for anything that could be exploited.

You can expect a first reply within a week. Fixes ship in a new release, with credit in the changelog unless you'd rather stay anonymous.

## Supported versions

Only the latest release gets fixes.
