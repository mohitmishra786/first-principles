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
        for name in ("skills", "evals", ".github", ".claude-plugin"):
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

    def test_unchecked_resize(self):
        # Without the check the byte count wraps and a tiny allocation succeeds.
        source = self.c / "examples/buffer.c"
        old = " || count > SIZE_MAX / sizeof **owner"
        self.assertIn(old, source.read_text())
        source.write_text(source.read_text().replace(old, ""))
        try:
            with self.assertRaisesRegex(ValueError, "buffer failed"):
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

    def test_experiments_reject_plausible_alternatives(self):
        # Each alternative agrees with the lesson on its easiest input.
        changes = {
            "thinking": (
                """    return any(all(plan.count(person) <= 2 for person in set(plan))
               for plan in product(*eligible))""",
                """    load = dict.fromkeys("AB", 0)
    for people in eligible:
        load[min(people, key=load.get)] += 1
    return max(load.values()) <= 2"""),
            "research": ("upper < target", "upper <= target"),
            "codebase-understanding": (
                'db.execute("insert into outbox values (?)", (event,))', "pass"),
            "debugging": ("elif value == reads[client]:", "elif client in reads:"),
            "code-reading": (
                """        trace.append(("done", depth))
    finally:
        trace.append(("exit", depth))""",
                """        trace.append(("done", depth))
    finally:
        # Print every exit together at the end, as a flat trace would.
        trace.append(("exit", depth))
        trace.sort(key=lambda event: event[0] == "exit")"""),
        }
        leaves = check.inventory(self.root)
        for name, (old, new) in changes.items():
            with self.subTest(name=name):
                leaf = leaves["first-principles-" + name]
                source = leaf / "examples/experiment.py"
                self.assertIn(old, source.read_text())
                source.write_text(source.read_text().replace(old, new))
                with self.assertRaisesRegex(ValueError, "AssertionError"):
                    check.isolated(leaf)

    def test_new_lessons_reject_plausible_alternatives(self):
        # Most alternatives agree with the lesson on its first example.
        changes = {
            "first-principles": ("experiment", "max(max(tests), sum(tests) / machines)",
                                 "sum(tests) / machines"),
            "deciding": ("demo", "b[0] - a[0]", "b[0] + a[0]"),
            "planning": ("demo", "days + max((visit(n, (*path, name)) for n in needs), default=0)",
                         "days + sum(visit(n, (*path, name)) for n in needs)"),
            "analyzing": ("demo", "rate * mix[kind]", "rate / len(mix)"),
            "writing": ("demo", 'rf"\\b{re.escape(w.casefold())}\\b"', "re.escape(w.casefold())"),
            "documenting": ("demo", "if not test.examples:", "if False:"),
            "presenting": ("demo", "waiting += talk[claim][1]", "keep |= set(talk[claim][1])"),
            "talking": ("demo", "gain[0] > half[0] and gain[1] > half[1]", "sum(gain) > sum(half)"),
            "testing": ("experiment", """        if out and start <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(""", """        if out and start <= out[-1][1]:
            out[-1] = (out[-1][0], max("""),
            "algorithms": ("demo", "if candidates[0] <= now - width:",
                           "if now >= width and values[candidates[0]] == values[now - width]:"),
            "data-modeling": ("demo", "paid_at IS NOT NULL AND shipped_at IS NOT NULL\n        AND ", ""),
            "api-design": ("demo", 'new["returns"] - old["returns"]', 'old["returns"] - new["returns"]'),
            "security": ("experiment", "(root / name).resolve().is_relative_to(root)",
                         "Path(os.path.normpath(root / name)).is_relative_to(root)"),
            "concurrency": ("experiment", "        look(state, own)\n        leave(name)(state, own)",
                            '        leave(name)(state, {"others": 1})'),
            "memory": ("demo", "if len(cache) > slots:", "if False:"),
            "systems-programming": ("demo", "while left:", "if left:"),
            "durability": ("demo", "steps[i + 1:]", "steps"),
            "distributed-systems": ("experiment", "== (r + w > n)", "== (r + w >= n)"),
        }
        self.assertEqual(len(changes), 18)
        leaves = check.inventory(self.root)
        for name, (page, old, new) in changes.items():
            with self.subTest(name=name):
                leaf = leaves[name if name == "first-principles" else "first-principles-" + name]
                source = leaf / f"examples/{page}.py"
                self.assertEqual(source.read_text().count(old), 1)
                source.write_text(source.read_text().replace(old, new))
                with self.assertRaisesRegex(ValueError, "failed"):
                    check.isolated(leaf)

    def test_measured_figures_stay_out_of_instructions(self):
        page = self.c / "SKILL.md"
        original = page.read_text()
        for figure in ("Reads take 80 ns.", "Expect 64 bytes.", "It saves 12%.", "It costs $5."):
            page.write_text(original + figure + "\n")
            with self.assertRaisesRegex(ValueError, "measured figure"):
                check.package(self.c)
        page.write_text(original + "Try 3 inputs, then 10 more.\n")
        check.package(self.c)

    def test_closing_rule_is_required(self):
        page = self.c / "SKILL.md"
        page.write_text(page.read_text().replace("Reply with what was asked", "Explain every step"))
        with self.assertRaisesRegex(ValueError, "closing rule"):
            check.package(self.c)

    def test_plugin_manifest(self):
        import json
        path = self.root / ".claude-plugin/plugin.json"
        original = json.loads(path.read_text())
        check.plugin(self.root)
        for bad in (original["skills"][1:], [*original["skills"], "./skills/none"]):
            path.write_text(json.dumps(dict(original, skills=bad)))
            with self.assertRaisesRegex(ValueError, "every skill"):
                check.plugin(self.root)
        unversioned = {k: v for k, v in original.items() if k != "version"}
        for bad in (dict(original, version="0.9.0"), unversioned):
            path.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError, "does not match the latest"):
                check.plugin(self.root)
        path.write_text(json.dumps(original))
        log = self.root / "CHANGELOG.md"
        text = log.read_text()
        log.write_text(text.replace("## Unreleased\n", "## Unreleased\n\n## 9.0.0, 2027-01-01\n", 1))
        with self.assertRaisesRegex(ValueError, "9.0.0, 2027"):
            check.plugin(self.root)
        log.write_text(text)
        path.write_text(json.dumps(dict(original, name="other")))
        with self.assertRaisesRegex(ValueError, "marketplace"):
            check.plugin(self.root)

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

    def test_standalone_notice(self):
        notice = self.c / "LICENSE"
        self.assertEqual(notice.read_bytes(), (check.ROOT / "LICENSE").read_bytes())
        notice.write_text("Incomplete notice")
        with self.assertRaisesRegex(ValueError, "notice"):
            check.package(self.c)
        notice.unlink()
        with self.assertRaisesRegex(ValueError, "notice"):
            check.package(self.c)

    def test_install_preflight(self):
        import discovery
        from unittest.mock import patch
        (self.c / "examples/.scratch.md").write_text("Invented note")
        with patch.object(discovery, "ROOT", self.root), patch.object(sys, "argv", ["discovery.py"]), \
                patch.object(discovery.subprocess, "run") as run:
            with self.assertRaisesRegex(ValueError, "hidden"):
                discovery.main()
            run.assert_not_called()

    def test_local_copies_stay_out_of_inventory(self):
        for folder in (".agents", ".claude", ".cursor"):
            shutil.copytree(self.c, self.root / folder / "skills" / check.C)
        self.assertEqual(check.inventory(self.root)[check.C], self.c)

    def test_cli_failure_keeps_output_local(self):
        import discovery
        from unittest.mock import patch
        with patch.object(discovery, "ROOT", self.root), patch.object(sys, "argv", ["discovery.py"]), \
                patch.object(discovery.subprocess, "run") as run:
            run.return_value.returncode = 1
            run.return_value.stdout = "Invented diagnostic"
            with self.assertRaisesRegex(ValueError, "status 1") as error:
                discovery.main()
            self.assertNotIn("Invented diagnostic", str(error.exception))
            env = run.call_args.kwargs["env"]
            self.assertEqual(env["DISABLE_TELEMETRY"], "1")
            self.assertEqual(env["npm_config_ignore_scripts"], "true")
            self.assertEqual(env["npm_config_audit"], "false")

    def test_project_boundary(self):
        import discovery
        project = self.root / "project"
        project.mkdir()
        installed = project / ".agents/skills" / check.C
        shutil.copytree(self.c, installed)
        (project / "skills-lock.json").write_text("{}")
        discovery.verify_project(project, {installed})
        (project / ".agents/extra.md").write_text("Invented note")
        with self.assertRaisesRegex(ValueError, "outside"):
            discovery.verify_project(project, {installed})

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
