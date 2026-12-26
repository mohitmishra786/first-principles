"""Prepare, blind and report manual two-session comparisons."""
import argparse
import collections
import json
import secrets
import sys
import tempfile
from pathlib import Path

from check import CASES, CHECKS, ROOT, cases, copy_leaf, inventory, package, require

CONDITIONS = ("baseline", "treatment")
DIMENSIONS = ("correctness", "mechanism", "verification", "usefulness")
LABELS = ("A", "B")
MODES = ("explicit", "routing")
SETTINGS = ("model", "effort", "tools", "budget")


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def read(path):
    data = json.loads(path.read_text())
    require(isinstance(data, dict), f"expected JSON object in {path}")
    return data


def prepare(root, name, case, mode, parent=None):
    leaf = inventory(root)[name]
    package(leaf)
    prompts = cases(root / "evals" / name)
    require(valid_case(case) and mode in MODES, "invalid case or mode")
    if case.startswith("local-"):
        local = root / ".local-cases" / name / case
        prompt = (local / "prompt.txt").read_text().strip()
        require(prompt and (local / "rubric.md").read_text().strip(), "empty local case")
    else:
        prompt = prompts[case]
    parent = Path(parent or tempfile.gettempdir()).resolve()
    require(not parent.is_relative_to(root.resolve()), "choose a workspace outside checkout")
    for p in [parent, *parent.parents]:
        for f in ("AGENTS.md", "AGENTS.override.md", ".agents/skills", ".git"):
            require(not (p / f).exists(), f"choose a clean parent without {p / f}")
    work = Path(tempfile.mkdtemp(prefix="trial-", dir=parent))
    trial = root / ".runs" / name / work.name
    trial.mkdir(mode=0o700, parents=True)
    settings = dict.fromkeys(SETTINGS, "")
    settings.update(isolated=None, matched=None, real=None)
    activation = {}
    for side in CONDITIONS:
        project = work / secrets.token_hex(5)
        project.mkdir()
        text = prompt
        if side == "treatment":
            copy_leaf(leaf, project / ".agents/skills" / name)
            if mode == "explicit":
                text = f"${name}\n\n{prompt}"
        (project / "task.txt").write_text(text + "\n")
        (trial / f"{side}.txt").touch()
        activation[side] = {"state": "unknown", "evidence": ""}
        print(f"{side}  Open only {project} in a fresh session. Send task.txt verbatim.")
        print(f"  Save final answer in {trial / (side + '.txt')}")
    save(trial / "session.json", dict(skill=name, case=case, mode=mode, synthetic=False,
                                      activation=activation, **settings))
    print("Match model, effort, tools and time budget. Confirm isolation and fill session.json.")
    print("Trial", trial.name, "— keep this directory private from both sessions.")
    return trial, work


def blind(trial):
    review = trial / "review"
    require(not review.exists(), "already blinded")
    require(all((trial / f"{s}.txt").read_text().strip() for s in CONDITIONS),
            "two responses required")
    order = list(CONDITIONS)
    secrets.SystemRandom().shuffle(order)
    mapping = dict(zip(LABELS, order))
    review.mkdir()
    save(trial / "key.json", mapping)
    for label, side in mapping.items():
        (review / f"{label}.txt").write_bytes((trial / f"{side}.txt").read_bytes())
    blank = dict.fromkeys(DIMENSIONS)
    blank.update(critical=[], excessive=None, irrelevant=None, reasoning=None, overbuilt=None)
    save(review / "scores.json", dict.fromkeys(LABELS, blank))
    print("Share only the review folder, natural prompt and rubric with the reviewer.", review)


def fields(obj, keys):
    require(isinstance(obj, dict) and set(obj) == set(keys), f"expected fields {keys}")


def score(card):
    ratings = DIMENSIONS
    flags = ("excessive", "irrelevant")
    # Retain the original eight-point scale for archived reviews.
    if isinstance(card, dict) and ("reasoning" in card or "overbuilt" in card):
        ratings += ("reasoning",)
        flags += ("overbuilt",)
    fields(card, (*ratings, *flags, "critical"))
    critical = card["critical"]
    require(isinstance(critical, list) and all(isinstance(e, str) and e.strip() for e in critical),
            "each critical error needs evidence")
    for key in ratings:
        n = card[key]
        require(n is None or (type(n) is int and 0 <= n <= 2), f"invalid {key}")
    for key in flags:
        require(card[key] is None or type(card[key]) is bool, f"invalid {key}")
    if None in card.values():
        return None
    return sum(card[k] for k in DIMENSIONS)


def compare(trial, name, synthetic=False):
    meta = read(trial / "session.json")
    fields(meta, ("skill", "case", "mode", "synthetic", "activation",
                  "real", "isolated", "matched", *SETTINGS))
    require(type(meta["synthetic"]) is bool, "invalid source")
    if meta["synthetic"] != synthetic:
        return None
    case, mode = meta["case"], meta["mode"]
    require(meta["skill"] == name and mode in MODES and isinstance(case, str)
            and valid_case(case), "invalid trial identity")
    for k in ("real", "isolated", "matched"):
        require(meta[k] is None or type(meta[k]) is bool, f"invalid {k}")
    fields(meta["activation"], CONDITIONS)
    for item in meta["activation"].values():
        fields(item, ("state", "evidence"))
        require(item["state"] in ("yes", "no", "unknown") and isinstance(item["evidence"], str)
                and (item["state"] == "unknown" or item["evidence"].strip()),
                "known activation needs evidence")
    require(all(isinstance(meta[k], str) for k in SETTINGS), "invalid settings")
    if not synthetic and meta["real"] is not True:
        return mode, case, "missing", "no confirmed real responses"
    if not (meta["isolated"] and meta["matched"] and all(meta[k].strip() for k in SETTINGS)):
        return mode, case, "inconclusive", "isolation or matching unconfirmed"
    review = trial / "review"
    if not (review / "scores.json").exists():
        return mode, case, "missing", "no review"
    key = read(trial / "key.json")
    fields(key, LABELS)
    require(sorted(key.values()) == sorted(CONDITIONS), "invalid blind key")
    cards = read(review / "scores.json")
    fields(cards, LABELS)
    by_side, words = {}, {}
    for label, side in key.items():
        answer = (trial / f"{side}.txt").read_text()
        require(answer.strip() and answer == (review / f"{label}.txt").read_text(),
                "missing or mismatched answer")
        by_side[side] = cards[label], score(cards[label])
        words[side] = len(answer.split())
    require(cards["A"].keys() == cards["B"].keys(), "mismatched rubric versions")
    if any(n is None for _, n in by_side.values()):
        return mode, case, "missing", "incomplete scores"
    lines, ranks, totals = [], [], []
    for side in CONDITIONS:
        card, total = by_side[side]
        totals.append(total)
        ranks.append(-1 if card["critical"] else total)
        dims = "/".join(str(card[k]) for k in DIMENSIONS)
        detail = "FAIL critical " + " | ".join(card["critical"]) if card["critical"] else "no critical"
        lines.append(f"  {side} {dims} = {total}/8, {detail}, excessive={card['excessive']}, "
                     f"reasoning={card.get('reasoning', 'unknown')}, "
                     f"overbuilt={card.get('overbuilt', 'unknown')}, words={words[side]}, "
                     f"irrelevant={card['irrelevant']}, activation={meta['activation'][side]['state']}")
    outcome = "win" if ranks[1] > ranks[0] else "loss" if ranks[1] < ranks[0] else "tie"
    return mode, case, outcome, f"raw delta {totals[1]-totals[0]:+d}\n" + "\n".join(lines)


def report(folder, name, synthetic=False):
    groups = collections.defaultdict(collections.Counter)
    for trial in sorted(folder.glob("trial-*")):
        try:
            result = compare(trial, name, synthetic)
        except (ValueError, OSError, TypeError) as e:
            raise ValueError(f"{trial.name}: {e}") from e
        if result:
            mode, case, status, detail = result
            groups[mode, case][status] += 1
            print(trial.name, mode, case, status, detail)
    paired = 0
    for mode in MODES:
        for case in sorted(CASES | {c for m, c in groups if m == mode}):
            counts = groups.get((mode, case))
            if not counts:
                print(mode, case, "missing run")
                continue
            completed = sum(counts[s] for s in ("win", "tie", "loss"))
            paired += completed
            print(mode, case, "repeated" if completed > 1 else "single" if completed else "unpaired",
                  " ".join(f"{k}={counts[k]}" for k in ("win", "tie", "loss", "missing", "inconclusive")))
    if not paired:
        print("No paired model results yet.")
    return groups


def valid_case(case):
    return case in CASES or (case.startswith("local-") and case[6:].isidentifier())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare")
    prep.add_argument("--case", default="normal")
    prep.add_argument("--mode", choices=MODES, default="explicit")
    prep.add_argument("--parent", type=Path)
    mask = sub.add_parser("blind")
    mask.add_argument("--trial", required=True)
    for p in (prep, mask, sub.add_parser("report")):
        p.add_argument("--skill", required=True, choices=CHECKS)
    args = parser.parse_args()
    folder = ROOT / ".runs" / args.skill
    if args.command == "prepare":
        require(valid_case(args.case), "unknown case")
        prepare(ROOT, args.skill, args.case, args.mode, args.parent)
    elif args.command == "blind":
        require(Path(args.trial).name == args.trial and args.trial.startswith("trial-"),
                "invalid trial name")
        blind(folder / args.trial)
    else:
        report(folder, args.skill)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
