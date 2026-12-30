"""Synthetic only. Never generate a model response or use a real run directory."""
import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import check
import eval as runner


class Synthetic(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.parent = Path(tmp.name)
        self.root = self.parent / "checkout"
        for name in ("skills", "evals", ".github"):
            shutil.copytree(check.ROOT / name, self.root / name)
        for page in [*check.ROOT.glob("*.md"), check.ROOT / "LICENSE"]:
            shutil.copy(page, self.root)
        self.folder = self.root / ".runs" / check.C
        self.out = io.StringIO()
        self.enterContext(contextlib.redirect_stdout(self.out))

    def fixture(self, a, b, error=None, mode="routing"):
        trial, work = runner.prepare(self.root, check.C, "normal", mode, self.parent)
        projects = sorted(work.iterdir(), key=lambda p: (p / ".agents").exists())
        base, treatment = projects
        self.assertEqual([p.name for p in base.iterdir()], ["task.txt"])
        self.assertEqual([p.parent.name for p in treatment.rglob("SKILL.md")], [check.C])
        self.assertEqual((treatment / "task.txt").read_text(),
                         ("" if mode == "routing" else f"${check.C}\n\n") + (base / "task.txt").read_text())
        for side in runner.CONDITIONS:
            (trial / f"{side}.txt").write_text("SYNTHETIC " + side)
        meta = runner.read(trial / "session.json")
        meta.update(dict.fromkeys(runner.SETTINGS, "synthetic"), synthetic=True, real=False, reviewer="human", isolation_evidence="simulated",
                    isolated=True, matched=True)
        if mode == "explicit":
            meta["activation"]["treatment"] = dict(state="yes", evidence="simulated trace")
        runner.save(trial / "session.json", meta)
        runner.blind(trial)
        path = trial / "review/scores.json"
        cards = runner.read(path)
        for label, side in runner.read(trial / "key.json").items():
            card = cards[label]
            card.update(dict.fromkeys(runner.DIMENSIONS, a if side == "baseline" else b),
                        excessive=False, irrelevant=False, reasoning=1, overbuilt=False,
                        assumptions=2, adherence=2, transfer="na", unsupported=False, completed=True)
            if side == "treatment" and error is not None:
                card["critical"] = [error]
        runner.save(path, cards)
        return trial

    def test_reporting(self):
        for pair in [(0, 2), (1, 1), (2, 0), (1, 2, "synthetic wrong target"), (1, None)]:
            self.fixture(*pair)
        self.assertFalse(runner.report(self.folder, check.C))
        self.assertIn("No paired model results yet.", self.out.getvalue())
        counts, = runner.report(self.folder, check.C, synthetic=True).values()
        self.assertEqual(counts, dict(win=1, tie=1, loss=2, missing=1))
        self.assertIn("FAIL critical", self.out.getvalue())

    def test_bad_scores(self):
        for pair in [(1, 2, "  "), (1, True), (3, 1)]:
            with self.assertRaises(ValueError):
                runner.compare(self.fixture(*pair), check.C, True)

    def test_isolation(self):
        trial = self.fixture(1, 1, mode="explicit")
        path = trial / "session.json"
        meta = runner.read(path)
        meta["isolated"] = None
        runner.save(path, meta)
        self.assertEqual(runner.compare(trial, check.C, True)[2], "inconclusive")
        with self.assertRaisesRegex(ValueError, "outside"):
            runner.prepare(self.root, check.C, "normal", "routing", self.root)
        (self.parent / "AGENTS.md").touch()
        with self.assertRaisesRegex(ValueError, "clean parent"):
            runner.prepare(self.root, check.C, "normal", "routing", self.parent)

    def test_unseen_case(self):
        case = "local-fresh1"
        local = self.root / ".local-cases" / check.C / case
        local.mkdir(parents=True)
        (local / "prompt.txt").write_text("An unseen question")
        (local / "rubric.md").write_text("Hidden reviewer notes")
        _, work = runner.prepare(self.root, check.C, case, "routing", self.parent)
        self.assertEqual(len(list(work.glob("*/task.txt"))), 2)
        for p in work.glob("*/task.txt"):
            self.assertEqual(p.read_text().strip(), "An unseen question")
        self.assertFalse(list(work.rglob("rubric.md")))

    def test_missing_activation_evidence(self):
        trial = self.fixture(1, 2)
        path = trial / "session.json"
        meta = runner.read(path)
        meta["activation"]["treatment"]["state"] = "yes"
        runner.save(path, meta)
        with self.assertRaisesRegex(ValueError, "activation"):
            runner.compare(trial, check.C, True)

    def test_review_dimensions(self):
        trial = self.fixture(1, 2)
        path = trial / "review/scores.json"
        cards = runner.read(path)
        for card in cards.values():
            card.update(reasoning=2, overbuilt=False)
        runner.save(path, cards)
        result = runner.compare(trial, check.C, True)
        self.assertIn("reasoning=2", result[3])
        self.assertIn("overbuilt=False", result[3])
        self.assertIn("words=", result[3])
        for key, bad in [("reasoning", 3), ("overbuilt", 1)]:
            with self.assertRaises(ValueError):
                runner.score(dict(cards["A"], **{key: bad}))

    def test_legacy_scores(self):
        card = dict.fromkeys(runner.DIMENSIONS, 2)
        card.update(critical=[], excessive=False, irrelevant=False)
        self.assertEqual(runner.score(card), 8)
        self.assertIsNone(runner.score(dict(card, reasoning=None, overbuilt=False)))

    def test_response_mismatch(self):
        trial = self.fixture(2, 1)
        (trial / "review/A.txt").write_text("changed after blinding")
        with self.assertRaisesRegex(ValueError, "mismatched"):
            runner.compare(trial, check.C, True)

    def test_all_public_inputs(self):
        leaves = check.inventory(self.root)
        for name, leaf in leaves.items():
            prompts = check.cases(self.root / "evals" / name)
            for case, prompt in prompts.items():
                for mode in runner.MODES:
                    with self.subTest(skill=name, case=case, mode=mode):
                        _, work = runner.prepare(self.root, name, case, mode, self.parent, leaves=leaves)
                        base, target = sorted(work.iterdir(), key=lambda p: (p / ".agents").exists())
                        self.assertEqual([p.name for p in base.iterdir()], ["task.txt"])
                        self.assertEqual((base / "task.txt").read_text().strip(), prompt)
                        invocation = f"${name}\n\n" if mode == "explicit" else ""
                        self.assertEqual((target / "task.txt").read_text().strip(), invocation + prompt)
                        expected = {Path("task.txt")}
                        for p in leaf.rglob("*"):
                            if p.is_file() and "__pycache__" not in p.parts:
                                expected.add(Path(".agents/skills") / name / p.relative_to(leaf))
                        actual = {p.relative_to(target) for p in target.rglob("*") if p.is_file()}
                        self.assertEqual(expected, actual)
                        self.assertFalse(any(p.name in {"AGENTS.md", "cases.json", "rubric.md"}
                                             for p in actual))

    def test_different_models_never_pool(self):
        members = {"one": [], "two": []}
        for model in ("one", "two", "one"):
            t = self.fixture(1, 2)
            members[model].append(t.name)
            path = t / "session.json"
            runner.save(path, dict(runner.read(path), model=model))
        groups = runner.report(self.folder, check.C, True)
        self.assertEqual(len(groups), 2)
        summaries = self.out.getvalue().split("  cohort ")[1:]
        for model, trials in members.items():
            summary, = [s for s in summaries if f"'model': '{model}'" in s]
            self.assertEqual(summary.splitlines()[1].split(), ["trials", *sorted(trials)])

    def test_revision_and_protocol_boundaries(self):
        t = self.fixture(1, 2)
        m = runner.read(t / "session.json")
        initial = runner.cohort(m, t)
        for k in (*runner.SETTINGS, *runner.REVISIONS, "mode", "case"):
            self.assertNotEqual(initial, runner.cohort(dict(m, **{k: "changed"}), t), k)
        self.assertEqual(initial, runner.cohort(m, Path("another-trial")))
        for unknown in ("unknown", "", None):
            partial = dict(m, model_version=unknown)
            self.assertNotEqual(runner.cohort(partial, t),
                                runner.cohort(partial, Path("another-trial")))

    def test_legacy_metadata(self):
        t = self.fixture(2, 1)
        path = t / "session.json"
        m = runner.read(path)
        old = {k: m[k] for k in ("skill", "case", "mode", "synthetic", "activation",
                                 "real", "isolated", "matched", "model", "effort", "tools", "budget")}
        runner.save(path, old)
        self.assertEqual(runner.compare(t, check.C, True)[2], "inconclusive")
        self.assertIn("unknown", runner.compare(t, check.C, True)[3])

    def test_missing_evidence(self):
        t = self.fixture(1, 2)
        path = t / "session.json"
        m = runner.read(path)
        runner.save(path, dict(m, isolation_evidence=""))
        self.assertEqual(runner.compare(t, check.C, True)[2], "inconclusive")

    def test_linked_hidden_resource_stays_out_of_archives(self):
        leaf = check.inventory(self.root)[check.C]
        sample = leaf / "examples/.notes/sample.md"
        sample.parent.mkdir()
        sample.write_text("Invented note")
        with (leaf / "SKILL.md").open("a") as md:
            md.write("\n[Note](examples/.notes/sample.md)\n")
        with self.assertRaisesRegex(ValueError, "hidden"):
            runner.prepare(self.root, check.C, "normal", "routing", self.parent)
        self.assertFalse(list(self.root.rglob("*.zip")))

    def test_archive_separation(self):
        from zipfile import ZipFile
        t = self.fixture(1, 1)
        with ZipFile(t / "baseline.zip") as base, ZipFile(t / "treatment.zip") as target:
            self.assertEqual(base.namelist(), ["task.txt"])
            self.assertEqual(base.read("task.txt"), target.read("task.txt"))
            self.assertEqual(target.read(f".agents/skills/{check.C}/LICENSE"),
                             (check.ROOT / "LICENSE").read_bytes())
            for file in target.namelist():
                self.assertTrue(file == "task.txt" or file.startswith(f".agents/skills/{check.C}/"))
                self.assertNotIn(Path(file).name, {"AGENTS.md", "cases.json", "rubric.md", "key.json"})

    def test_invalid_new_dimensions(self):
        t = self.fixture(1, 2)
        card = runner.read(t / "review/scores.json")["B"]
        for field, bad in [("unsupported", 1), ("adherence", False), ("completed", 2),
                           ("transfer", -1), ("assumptions", "strong")]:
            with self.assertRaises(ValueError):
                runner.score(dict(card, **{field: bad}))
        path = t / "session.json"
        m = runner.read(path)
        m["metrics"]["baseline"]["tokens"] = -1
        runner.save(path, m)
        with self.assertRaisesRegex(ValueError, "tokens"):
            runner.compare(t, check.C, True)

    def test_conflicting_evidence(self):
        trial = self.fixture(1, 2, mode="explicit")
        path = trial / "session.json"
        original = runner.read(path)
        self.assertEqual(runner.compare(trial, check.C, True)[2], "win")
        for side, state in [("baseline", "yes"), ("treatment", "no"), ("treatment", "unknown")]:
            m = dict(original, activation=dict(original["activation"]))
            m["activation"][side] = dict(state=state, evidence="simulated trace")
            runner.save(path, m)
            with self.subTest(side=side):
                self.assertEqual(runner.compare(trial, check.C, True)[2], "inconclusive")
        runner.save(path, dict(original, isolation_evidence="unknown"))
        self.assertEqual(runner.compare(trial, check.C, True)[2], "inconclusive")
