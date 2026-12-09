"""Tests for skills/fast-mvp/scripts/traceability.py.

Run from the repo root:  python3 -m unittest discover -s tests -v
Standard library only, like the script itself.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "fast-mvp", "scripts", "traceability.py")
FIXTURES = os.path.join(ROOT, "tests", "fixtures")


def run(project, *args):
    """Run the checker and return (exit_code, stdout, stderr)."""
    proc = subprocess.run(
        [sys.executable, "-I", SCRIPT, project, *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return proc.returncode, proc.stdout, proc.stderr


def run_json(project, *args):
    code, out, _ = run(project, "--json", *args)
    return code, json.loads(out)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


class TracedProject(unittest.TestCase):
    project = os.path.join(FIXTURES, "traced")

    def test_passes_all_stages(self):
        code, r = run_json(self.project)
        self.assertEqual(code, 0)
        self.assertTrue(r["ok"])
        self.assertEqual(r["errors"], [])

    def test_counts(self):
        _, r = run_json(self.project)
        self.assertEqual(r["use_cases"], 3)
        self.assertEqual(r["requirements"], 4)
        self.assertEqual(r["must_should"], 3)  # FR-04 is a Could
        self.assertEqual(r["screens"], 2)
        self.assertEqual(r["test_files"], 1)
        self.assertEqual(r["requirements_tested"], 3)

    def test_could_requirement_is_a_warning_not_an_error(self):
        _, r = run_json(self.project)
        self.assertTrue(any("FR-04" in w and "Could" in w for w in r["warnings"]))

    def test_srs_stage_skips_screens_and_tests(self):
        code, r = run_json(self.project, "--stage", "srs")
        self.assertEqual(code, 0)
        self.assertEqual(r["screens"], 0)
        self.assertEqual(r["test_files"], 0)

    def test_text_output_ends_with_pass(self):
        code, out, _ = run(self.project)
        self.assertEqual(code, 0)
        self.assertEqual(out.strip().splitlines()[-1], "PASS")

    def test_piped_output_is_utf8(self):
        # Agents read the output through a pipe; on Windows that used to be the ANSI code page.
        proc = subprocess.run([sys.executable, "-I", SCRIPT, self.project], capture_output=True)
        out = proc.stdout.decode("utf-8")  # strict: raises if the bytes aren't UTF-8
        self.assertIn("'Could' — MVPs", out)


class GapsProject(unittest.TestCase):
    project = os.path.join(FIXTURES, "gaps")

    @classmethod
    def setUpClass(cls):
        cls.code, cls.r = run_json(cls.project)
        cls.errors = "\n".join(cls.r["errors"])

    def test_fails(self):
        self.assertEqual(self.code, 1)
        self.assertFalse(self.r["ok"])

    def test_use_case_without_requirement(self):
        self.assertIn("UC-03 has no requirement", self.errors)

    def test_requirement_citing_unknown_use_case(self):
        self.assertIn("FR-03 cites UC-09", self.errors)

    def test_requirement_citing_no_use_case(self):
        self.assertIn("FR-04 cites no use case", self.errors)

    def test_requirement_on_no_screen(self):
        self.assertIn("FR-02 (Must) appears on no screen", self.errors)

    def test_screen_citing_unknown_requirement(self):
        self.assertIn("SCR-01 references FR-07", self.errors)

    def test_untested_requirement(self):
        self.assertIn("FR-02 (Must) is not named in any test", self.errors)

    def test_screen_with_no_requirement_is_a_warning(self):
        self.assertTrue(any("SCR-02" in w for w in self.r["warnings"]))


class Stages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.project = os.path.join(self.tmp, "app")
        shutil.copytree(os.path.join(FIXTURES, "traced"), self.project)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_missing_tests_are_skipped_by_default(self):
        shutil.rmtree(os.path.join(self.project, "e2e"))
        code, r = run_json(self.project)
        self.assertEqual(code, 0)
        self.assertTrue(any(s.startswith("build:") for s in r["skipped"]))

    def test_missing_tests_fail_when_build_stage_is_asked_for(self):
        shutil.rmtree(os.path.join(self.project, "e2e"))
        code, r = run_json(self.project, "--stage", "build")
        self.assertEqual(code, 1)
        self.assertTrue(any("No test files found" in e for e in r["errors"]))

    def test_missing_design_fails_when_design_stage_is_asked_for(self):
        os.remove(os.path.join(self.project, "DESIGN.md"))
        code, r = run_json(self.project, "--stage", "design")
        self.assertEqual(code, 1)
        self.assertTrue(any("No screens found" in e for e in r["errors"]))

    def test_tests_under_node_modules_are_ignored(self):
        shutil.rmtree(os.path.join(self.project, "e2e"))
        write(os.path.join(self.project, "node_modules", "pkg", "x.spec.ts"),
              'test("FR-01 FR-02 FR-03", () => {});\n')
        code, r = run_json(self.project, "--stage", "build")
        self.assertEqual(code, 1)
        self.assertEqual(r["test_files"], 0)


class Inputs(unittest.TestCase):
    def test_missing_docs_exit_2(self):
        tmp = tempfile.mkdtemp()
        try:
            code, _, err = run(tmp)
            self.assertEqual(code, 2)
            self.assertIn("docs/FLOWS.md", err)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_scope_cap_note_above_15_requirements(self):
        tmp = tempfile.mkdtemp()
        try:
            flows = "\n".join(f"### UC-{i:02d} Use case {i}" for i in range(1, 17))
            srs = "\n".join(f"### FR-{i:02d} Requirement {i}  (UC-{i:02d}) · Must" for i in range(1, 17))
            write(os.path.join(tmp, "docs", "FLOWS.md"), flows)
            write(os.path.join(tmp, "docs", "SRS.md"), srs)
            code, out, _ = run(tmp, "--stage", "srs")
            self.assertEqual(code, 0)
            self.assertIn("16 Must/Should requirements", out)
            self.assertIn("soft cap", out)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
