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
        for page in check.ROOT.glob("*.md"):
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
        meta.update(dict.fromkeys(runner.SETTINGS, "synthetic"), synthetic=True, real=False,
                    isolated=True, matched=True)
        runner.save(trial / "session.json", meta)
        runner.blind(trial)
        path = trial / "review/scores.json"
        cards = runner.read(path)
        for label, side in runner.read(trial / "key.json").items():
            card = cards[label]
            card.update(dict.fromkeys(runner.DIMENSIONS, a if side == "baseline" else b),
                        excessive=False, irrelevant=False, reasoning=1, overbuilt=False)
            if side == "treatment" and error is not None:
                card["critical"] = [error]
        runner.save(path, cards)
        return trial

    def test_reporting(self):
        for pair in [(0, 2), (1, 1), (2, 0), (1, 2, "synthetic wrong target"), (1, None)]:
            self.fixture(*pair)
        self.assertFalse(runner.report(self.folder, check.C))
        self.assertIn("No paired model results yet.", self.out.getvalue())
        counts = runner.report(self.folder, check.C, synthetic=True)["routing", "normal"]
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
        for name, leaf in check.inventory(self.root).items():
            prompts = check.cases(self.root / "evals" / name)
            for case, prompt in prompts.items():
                for mode in runner.MODES:
                    with self.subTest(skill=name, case=case, mode=mode):
                        _, work = runner.prepare(self.root, name, case, mode, self.parent)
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
