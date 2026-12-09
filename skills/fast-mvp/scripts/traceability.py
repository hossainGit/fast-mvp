#!/usr/bin/env python3
"""Check that use cases, requirements, screens and tests line up.

Usage:
    python3 traceability.py <project-dir> [--stage srs|design|build|all] [--json]

Reads:
    docs/FLOWS.md   -> use cases, headings like "### UC-01 Title"
    docs/SRS.md     -> requirements, headings like "### FR-03 Title (UC-03) · Must"
    DESIGN.md       -> screens, headings like "### SCR-02 Name" with "Satisfies: FR-01, FR-02"
    test files      -> any *.test.* / *.spec.* file (or files under e2e/ or tests/) mentioning FR-xx

Checks (later stages include earlier ones):
    srs     every UC has >=1 FR; every FR cites >=1 UC that exists
    design  every Must/Should FR appears on >=1 screen; screens cite only real FRs
    build   every Must/Should FR is named in >=1 test

Exit code 0 when there are no errors (warnings allowed), 1 otherwise, 2 on bad input.
Standard library only.
"""
import argparse
import json
import os
import re
import sys

ID_RE = {
    "UC": re.compile(r"\bUC-(\d+)\b"),
    "FR": re.compile(r"\bFR-(\d+)\b"),
    "SCR": re.compile(r"\bSCR-(\d+)\b"),
}
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
PRIORITY_RE = re.compile(r"\b(Must|Should|Could|Won't|Wont)\b", re.IGNORECASE)
SKIP_DIRS = {"node_modules", ".next", ".git", ".vercel", "dist", "build", ".turbo", "coverage"}
TEST_FILE_RE = re.compile(r"\.(test|spec)\.(t|j)sx?$|\.(test|spec)\.(mjs|cjs)$")
STAGES = ["srs", "design", "build"]


def norm(prefix, num):
    return f"{prefix}-{int(num):02d}"


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


def sections(text, prefix):
    """Yield (id, heading_text, body) for headings whose first ID is prefix-NN."""
    lines = text.splitlines()
    found = []
    for i, line in enumerate(lines):
        m = HEADING_RE.match(line)
        if not m:
            continue
        level, title = len(m.group(1)), m.group(2)
        idm = re.match(rf"\s*\**\s*{prefix}-(\d+)\b", title)
        if idm:
            found.append((i, level, norm(prefix, idm.group(1)), title))
    out = []
    for k, (i, level, sid, title) in enumerate(found):
        end = len(lines)
        for j in range(i + 1, len(lines)):
            m = HEADING_RE.match(lines[j])
            if m and len(m.group(1)) <= level:
                end = j
                break
        out.append((sid, title, "\n".join(lines[i + 1:end])))
    return out


def refs(text, prefix):
    return {norm(prefix, n) for n in ID_RE[prefix].findall(text or "")}


def find_test_text(root):
    chunks, files = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        rel = os.path.relpath(dirpath, root)
        in_test_dir = any(p in ("e2e", "tests", "__tests__") for p in rel.split(os.sep))
        for fn in filenames:
            if TEST_FILE_RE.search(fn) or (in_test_dir and re.search(r"\.(t|j)sx?$", fn)):
                p = os.path.join(dirpath, fn)
                t = read(p)
                if t is not None:
                    chunks.append(t)
                    files.append(os.path.relpath(p, root))
    return "\n".join(chunks), files


def main():
    # Agents read this output through a pipe. On Windows a pipe defaults to the ANSI code page,
    # which turns the em dashes and middle dots below into garbage, so always write UTF-8.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", help="project root")
    ap.add_argument("--stage", choices=STAGES + ["all"], default="all",
                    help="how far to check (default: all, skipping stages whose files don't exist yet)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    a = ap.parse_args()

    root = a.project
    flows = read(os.path.join(root, "docs", "FLOWS.md"))
    srs = read(os.path.join(root, "docs", "SRS.md"))
    design = read(os.path.join(root, "DESIGN.md")) or read(os.path.join(root, "docs", "DESIGN.md"))

    if flows is None or srs is None:
        print("Need docs/FLOWS.md and docs/SRS.md to check traceability.", file=sys.stderr)
        return 2

    errors, warnings, skipped = [], [], []

    ucs = {sid: title for sid, title, _ in sections(flows, "UC")}
    frs = {}
    for sid, title, body in sections(srs, "FR"):
        pm = PRIORITY_RE.search(title) or PRIORITY_RE.search(body[:300])
        prio = pm.group(1).capitalize() if pm else "Must"
        frs[sid] = {"title": title, "ucs": refs(title + "\n" + body, "UC"), "priority": prio}

    if not ucs:
        errors.append("No use cases found in docs/FLOWS.md (expected headings like '### UC-01 Title').")
    if not frs:
        errors.append("No requirements found in docs/SRS.md (expected headings like '### FR-01 Title (UC-01) · Must').")

    # --- srs stage
    cited_ucs = set().union(*[f["ucs"] for f in frs.values()]) if frs else set()
    for uc in sorted(ucs):
        if uc not in cited_ucs:
            errors.append(f"{uc} has no requirement (no FR cites it).")
    for fr, f in sorted(frs.items()):
        if not f["ucs"]:
            errors.append(f"{fr} cites no use case.")
        for uc in sorted(f["ucs"] - set(ucs)):
            errors.append(f"{fr} cites {uc}, which isn't defined in FLOWS.md.")
        if f["priority"] in ("Could", "Won't", "Wont"):
            warnings.append(f"{fr} is '{f['priority']}' — MVPs usually cut these to the Not-in-v1 list.")

    build_frs = {k for k, v in frs.items() if v["priority"] in ("Must", "Should")}
    stage_idx = STAGES.index(a.stage) if a.stage != "all" else len(STAGES) - 1

    # --- design stage
    screens = {}
    if stage_idx >= 1:
        if design is None or not sections(design, "SCR"):
            if a.stage == "all":
                skipped.append("design: no DESIGN.md screens yet (headings like '### SCR-01 Name')")
            else:
                errors.append("No screens found in DESIGN.md (expected headings like '### SCR-01 Name').")
        else:
            for sid, title, body in sections(design, "SCR"):
                screens[sid] = refs(body, "FR")
            on_screen = set().union(*screens.values()) if screens else set()
            for fr in sorted(build_frs - on_screen):
                errors.append(f"{fr} ({frs[fr]['priority']}) appears on no screen in DESIGN.md.")
            for scr, frefs in sorted(screens.items()):
                if not frefs:
                    warnings.append(f"{scr} satisfies no requirement — is it needed?")
                for fr in sorted(frefs - set(frs)):
                    errors.append(f"{scr} references {fr}, which isn't in SRS.md.")

    # --- build stage
    tested = set()
    test_files = []
    if stage_idx >= 2:
        test_text, test_files = find_test_text(root)
        if not test_files:
            if a.stage == "all":
                skipped.append("build: no test files yet")
            else:
                errors.append("No test files found (*.test.ts, *.spec.ts, or files under e2e/ / tests/).")
        else:
            tested = refs(test_text, "FR")
            for fr in sorted(build_frs - tested):
                errors.append(f"{fr} ({frs[fr]['priority']}) is not named in any test title.")
            for fr in sorted(tested - set(frs)):
                warnings.append(f"Tests mention {fr}, which isn't in SRS.md.")

    result = {
        "use_cases": len(ucs),
        "requirements": len(frs),
        "must_should": len(build_frs),
        "screens": len(screens),
        "test_files": len(test_files),
        "requirements_tested": len(tested & build_frs),
        "errors": errors,
        "warnings": warnings,
        "skipped": skipped,
        "ok": not errors,
    }

    if a.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Use cases: {result['use_cases']}  Requirements: {result['requirements']} "
              f"(Must/Should: {result['must_should']})  Screens: {result['screens']}  "
              f"Test files: {result['test_files']}  Tested Must/Should: {result['requirements_tested']}")
        if len(build_frs) > 15:
            print(f"Note: {len(build_frs)} Must/Should requirements — above the ~15 MVP soft cap.")
        for s in skipped:
            print(f"SKIPPED  {s}")
        for w in warnings:
            print(f"WARN     {w}")
        for e in errors:
            print(f"ERROR    {e}")
        print("PASS" if not errors else f"FAIL ({len(errors)} error(s))")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
