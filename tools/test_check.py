import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check


class Rejections(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in ("skills", "evals", ".github"):
            shutil.copytree(check.ROOT / name, self.root / name)
        for page in [*check.ROOT.glob("*.md"), check.ROOT / "LICENSE"]:
            shutil.copy(page, self.root)
        self.c = check.inventory(self.root)[check.C]

    def test_layout(self):
        other = self.root / "skills/other/c" / check.C
        shutil.copytree(self.c, other)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            check.inventory(self.root)
        (self.root / "skills/SKILL.md").touch()
        with self.assertRaisesRegex(ValueError, "layout"):
            check.inventory(self.root)

    def test_package(self):
        md = self.c / "SKILL.md"
        body = md.read_text()
        for bad in [body.replace(check.C, "wrong"), body.replace("Explain", "x" * 1025),
                    body.replace("Explain", "Bad: field"), body + "[bad](missing)",
                    body + "[bad](../../../..//README.md)", body.replace("examples/", "")]:
            md.write_text(bad)
            with self.assertRaises(ValueError):
                check.package(self.c)

    def test_cases(self):
        folder = self.root / "evals" / check.C
        (folder / "cases.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "prompt"):
            check.cases(folder)

    def test_wrong_output(self):
        source = self.c / "examples/swap.c"
        source.write_text(source.read_text().replace("same %d", "wrong %d"))
        try:
            with self.assertRaisesRegex(ValueError, "expected"):
                check.isolated(self.c)
        except check.Missing as exc:
            self.skipTest(str(exc))

    @unittest.skipUnless(shutil.which("rustc"), "rustc unavailable")
    def test_wrong_diagnostic(self):
        source = self.root / "typo.rs"
        source.write_text("fn main() { let = ; }")
        with self.assertRaisesRegex(ValueError, "expected only E0502"):
            check.rust_error(self.root, source.name, "E0502")

    def test_wrong_denominator(self):
        leaf = check.inventory(self.root)[check.RESEARCH]
        source = leaf / "examples/cache_model.py"
        source.write_text(source.read_text().replace("total / baseline", "path / args['read_ms']"))
        with self.assertRaisesRegex(ValueError, "expected"):
            check.isolated(leaf)

    def test_eviction_before_rejection(self):
        leaf = check.inventory(self.root)[check.BUILD]
        source = leaf / "examples/jobs.py"
        source.write_text(source.read_text().replace("return False",
                          "self._waiting.popleft()\n            return False"))
        with self.assertRaisesRegex(ValueError, "failed"):
            check.isolated(leaf)

    def test_bad_name(self):
        for name in ("a--b", "Capital", "-a", "a-", "a" * 65):
            with self.assertRaisesRegex(ValueError, "bad leaf name"):
                check.package(self.root / name)

    def test_missing_example(self):
        (self.c / "examples/trace.md").unlink()
        with self.assertRaisesRegex(ValueError, "broken"):
            check.package(self.c)

    def test_after_running_the_tutorial(self):
        leaf = check.inventory(self.root)[check.BUILD]
        check.run(leaf / "examples", sys.executable, "-E", "-m", "unittest", "test_jobs")
        check.package(leaf)
        check.isolated(leaf)

    def test_root_links(self):
        with (self.root / "DESIGN.md").open("a") as page:
            page.write("[missing](NO_SUCH_DOCUMENT.md)")
        with self.assertRaisesRegex(ValueError, "documentation link"):
            check.inventory(self.root)

    def test_reader_links(self):
        template = ".github/PULL_REQUEST_TEMPLATE.md"
        issue = ".github/ISSUE_TEMPLATE/incorrect_example.yml"
        for page, extra, why in [
                (template, "[guide](../NO_SUCH.md)", "broken documentation link"),
                (issue, f"# [policy]({check.REPO}/blob/main/NO_SUCH.md)", "broken documentation link"),
                ("README.md", f"[license]({check.REPO}/blob/main/LICENCE)", "broken documentation link"),
                ("README.md", f"[tree]({check.REPO}/tree/main/skils)", "broken documentation link"),
                ("README.md", f"[catalog]({check.REPO}#catalogue)", "missing heading"),
                ("README.md", "[gates](evals/README.md#no-such-gate)", "missing heading"),
                ("README.md", "\n[notes]: NO_SUCH.md", "broken documentation link"),
                ("README.md", "[outside](../NO_SUCH.md)", "broken documentation link")]:
            with self.subTest(page=page, extra=extra):
                path = self.root / page
                original = path.read_text()
                path.write_text(original + "\n" + extra + "\n")
                with self.assertRaisesRegex(ValueError, why):
                    check.documentation(self.root)
                path.write_text(original)
        with (self.root / "README.md").open("a") as page:
            page.write(f"[a](evals/README.md#evidence-gates) [b]({check.REPO}/tree/main/skills)\n")
        check.documentation(self.root)

    def test_heading_fragments(self):
        text = "# What's new?\n## A - B\n## [Linked](x.md) `code`\n## A - B\n```sh\n# comment\n```\n"
        self.assertEqual(check.anchors(text), {"whats-new", "a---b", "linked-code", "a---b-1"})

    def test_workflow_policy(self):
        check.workflows(self.root)
        path = self.root / ".github/workflows/check.yml"
        original = path.read_text()
        sha = original.split("actions/checkout@")[1][:40]
        for old, new, why in [
                (f"@{sha}", "@v7", "pin"),
                (f"{sha} # v", f"{sha} # ", "pin"),
                ("  pull_request:", "  pull_request_target:", "pull_request_target"),
                ("contents: read", "contents: write", "contents: read"),
                ("contents: read\n", "contents: read\n  actions: write\n", "contents: read"),
                ("  check:\n", "  check:\n    permissions: write-all\n", "contents: read"),
                ("persist-credentials: false", "persist-credentials: true", "credentials"),
                ("persist-credentials: false", "# persist-credentials: false", "credentials"),
                ("    timeout-minutes: 5\n", "", "timeout"),
                ("    timeout-minutes: 5\n", "    continue-on-error: true\n", "continue-on-error"),
                ("DISABLE_TELEMETRY: '1'", "TOKEN: ${{ secrets.X }}", "secrets")]:
            with self.subTest(new=new):
                self.assertIn(old, original)
                path.write_text(original.replace(old, new, 1))
                with self.assertRaisesRegex(ValueError, why):
                    check.workflows(self.root)

    def test_compiler_selection(self):
        real = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
        if not real:
            self.skipTest("C compiler unavailable")
        marker = self.root / "used"
        # A space in the path proves the value is not split or parsed by a shell.
        wrapper = self.root / "my cc"
        wrapper.write_text(f'#!/bin/sh\n: > "{marker}"\nexec "{real}" "$@"\n')
        wrapper.chmod(0o755)
        with mock.patch.dict(os.environ, CC=str(wrapper)):
            check.isolated(self.c)
        self.assertTrue(marker.exists())
        for bad in ("no-such-compiler", f"{real} -O2", f"{real}; true"):
            with self.subTest(CC=bad), mock.patch.dict(os.environ, CC=bad):
                with self.assertRaisesRegex(ValueError, "CC must name"):
                    check.c_compiler()

    def test_regressions_cannot_vanish(self):
        tools = self.root / "tools"
        tools.mkdir()
        with self.assertRaises(ValueError):
            check.regressions(self.root, strict=False)
        test = tools / "test_sample.py"
        body = "import unittest\nclass T(unittest.TestCase):\n    def test_x(self): "
        test.write_text(body + "self.skipTest('no compiler')\n")
        check.regressions(self.root, strict=False)
        with self.assertRaisesRegex(ValueError, "1 regression tests skipped"):
            check.regressions(self.root, strict=True)
        test.write_text(body + "self.assertEqual(1, 2)\n")
        with self.assertRaisesRegex(ValueError, "test_x .*\n(.*\n)*.*1 != 2"):
            check.regressions(self.root, strict=False)
        test.write_text(body + "pass\n")
        check.regressions(self.root, strict=True)

    def test_scenarios_reject_plausible_regressions(self):
        # Each variant still runs. A behavioral assertion must detect the error.
        changes = {
            "thinking": ("demo", "<= window", "< window"),
            "research": ("demo", "add(row.origin)", "add(row.label)"),
            "learning": ("demo", "exposure += units", "exposure = units"),
            "code-reading": ("demo", "value is not None", "value"),
            "codebase-understanding": ("demo", "if preview", "if not preview"),
            "system-design": ("demo", "capacity - arrivals", "capacity"),
            "debugging": ("demo", 'list(template["tags"])', 'template["tags"]'),
            "optimization": ("demo", "q in index", "q in ids"),
            "code-review": ("base", "requested is None", "not requested"),
        }
        leaves = check.inventory(self.root)
        for name, (module, old, new) in changes.items():
            with self.subTest(name=name):
                leaf = leaves["first-principles-" + name]
                source = leaf / "examples" / (module + ".py")
                self.assertIn(old, source.read_text())
                source.write_text(source.read_text().replace(old, new))
                with self.assertRaisesRegex(ValueError, "AssertionError"):
                    check.isolated(leaf)

    def test_case_independence_and_duplicates(self):
        import json
        folder = self.root / "evals" / check.C
        path = folder / "cases.json"
        original = json.loads(path.read_text())
        for bad in ["What if all four must begin at 9 and no interviewer can take two at once?",
                    "Explain this working list comprehension in plain language. There is no failure.",
                    "Only explain how short-circuit evaluation works in this one boolean expression.",
                    "Please diagnose why this code returns the wrong result before changing its performance.",
                    "  " + original["normal"].upper()]:
            path.write_text(json.dumps(dict(original, tricky=bad)))
            with self.assertRaises(ValueError):
                check.cases(folder)
        path.write_text('{"normal":"duplicate",' + json.dumps(original)[1:])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            check.cases(folder)

    def test_contamination(self):
        for extra in ("rubric.md", "AGENTS.md", "before", "result.o", ".env"):
            path = self.c / extra
            path.touch()
            with self.assertRaises(ValueError):
                check.package(self.c)
            path.unlink()

    def test_install_has_no_extras(self):
        import discovery
        dest = self.root / "copy" / check.C
        shutil.copytree(self.c, dest)
        (dest / "extra.txt").write_text("not in source")
        with self.assertRaises(ValueError):
            discovery.verify_copy(self.c, dest)

    def test_incomplete_and_unrated_cases(self):
        import json
        folder = self.root / "evals" / check.C
        file = folder / "cases.json"
        prompts = json.loads(file.read_text())
        file.write_text(json.dumps({k: prompts[k] for k in check.CORE}))
        with self.assertRaisesRegex(ValueError, "prompt"):
            check.cases(folder)
        file.write_text(json.dumps(prompts))
        key = folder / "rubric.md"
        key.write_text(key.read_text().replace("**transfer**", "**normal**"))
        with self.assertRaisesRegex(ValueError, "rubric"):
            check.cases(folder)

    def test_reference_cannot_disappear_silently(self):
        ref = self.c / "references/decisions.md"
        ref.write_text("")
        with self.assertRaises(ValueError):
            check.package(self.c)

    def test_cross_skill_duplicate(self):
        import json
        directory = self.root / "evals"
        prompts = check.cases(directory / check.RUST)
        prompts["brief"] = check.cases(directory / check.C)["brief"]
        (directory / check.RUST / "cases.json").write_text(json.dumps(prompts))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            check.catalog_cases(self.root)
