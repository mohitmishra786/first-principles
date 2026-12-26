"""Prepare, blind and report manual two-session comparisons."""
import argparse
import collections
import hashlib
import json
import secrets
import sys
import tempfile
import zipfile
from pathlib import Path

from check import CASES, CHECKS, ROOT, cases, copy_leaf, inventory, package, require, unique_fields

CONDITIONS = ("baseline", "treatment")
DIMENSIONS = ("correctness", "mechanism", "verification", "usefulness")
LABELS = ("A", "B")
MODES = ("explicit", "routing")
OLD_SETTINGS = ("model", "effort", "tools", "budget")
SETTINGS = (*OLD_SETTINGS, "model_version", "environment", "reviewer")
REVISIONS = ("skill_revision", "prompt_revision", "rubric_revision")
METRICS = ("tool_calls", "tokens", "elapsed_ms")
UNKNOWN = ("", "unknown", "n/a", "unavailable")
EXTRA = ("assumptions", "adherence", "transfer", "unsupported", "completed")


def fingerprint(parts):
    digest = hashlib.sha256()
    for label, content in parts:
        digest.update(json.dumps([label, len(content)]).encode())
        digest.update(content)
    return digest.hexdigest()


def cohort(meta, trial):
    keys = ("mode", "case", *SETTINGS, *REVISIONS)
    values = tuple(meta.get(k) or "unknown" for k in keys)
    # Missing identifiers must never cause even two historical trials to pool.
    if any(v.strip().lower() in UNKNOWN for v in values):
        return (*values, trial.name)
    return values


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def read(path):
    data = json.loads(path.read_text(), object_pairs_hook=unique_fields)
    require(isinstance(data, dict), f"expected JSON object in {path}")
    return data


def prepare(root, name, case, mode, parent=None, *, leaves=None):
    leaf = (leaves or inventory(root))[name]
    package(leaf)
    key = root / "evals" / name / "rubric.md"
    prompts = cases(key.parent)
    require(valid_case(case) and mode in MODES, "invalid case or mode")
    if case.startswith("local-"):
        local = root / ".local-cases" / name / case
        key = local / "rubric.md"
        prompt = (local / "prompt.txt").read_text().strip()
        require(prompt and (local / "rubric.md").read_text().strip(), "empty local case")
    else:
        require(case in prompts, "case unavailable for this skill")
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
    settings.update(isolated=None, matched=None, real=None, isolation_evidence="",
                    metrics={side: dict.fromkeys(METRICS) for side in CONDITIONS},
                    prompt_revision=fingerprint([("prompt", prompt.encode())]),
                    rubric_revision=fingerprint([("case", key.read_bytes()),
                                                 ("anchors", (root / "evals/README.md").read_bytes())]),
                    skill_revision=fingerprint((str(p.relative_to(leaf)), p.read_bytes())
                                               for p in sorted(leaf.rglob("*"))
                                               if p.is_file() and "__pycache__" not in p.parts))
    # Transfer only one archive to each clean host. Never expose the trial folder.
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
        with zipfile.ZipFile(trial / f"{side}.zip", "w") as bundle:
            for path in project.rglob("*"):
                if path.is_file():
                    bundle.write(path, path.relative_to(project))
        (trial / f"{side}.txt").touch()
        activation[side] = {"state": "unknown", "evidence": ""}
        print(f"{side}  Transfer only {trial / (side + '.zip')} to its own clean host.")
        print(f"  Local staging copy {project}. On the host unpack as /task and send task.txt verbatim.")
        print(f"  Save final answer in {trial / (side + '.txt')}")
    save(trial / "session.json", dict(skill=name, case=case, mode=mode, synthetic=False,
                                      activation=activation, **settings))
    print("Never open sibling staging folders directly. Use separate hosts and fill session.json.")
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
    blank.update(dict.fromkeys(EXTRA))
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
    if isinstance(card, dict) and any(k in card for k in EXTRA):
        fields(card, (*DIMENSIONS, "critical", "reasoning", "overbuilt",
                      "irrelevant", "excessive", *EXTRA))
        for k in ("assumptions", "adherence", "transfer"):
            n = card[k]
            require(n is None or n == "na" or type(n) is int and 0 <= n <= 2, f"invalid {k}")
        for k in ("unsupported", "completed"):
            require(card[k] is None or type(card[k]) is bool, f"invalid {k}")
    else:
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
    common = ("skill", "case", "mode", "synthetic", "activation", "real", "isolated", "matched")
    legacy = set(meta) == set(common + OLD_SETTINGS)
    if not legacy:
        fields(meta, (*common, *SETTINGS, *REVISIONS, "metrics", "isolation_evidence"))
        fields(meta["metrics"], CONDITIONS)
        for values in meta["metrics"].values():
            fields(values, METRICS)
            for k, v in values.items():
                require(v is None or type(v) is int and v >= 0, f"invalid {k}")
        require(all(isinstance(meta[k], str) and len(meta[k]) == 64 and
                    all(c in "0123456789abcdef" for c in meta[k]) for k in REVISIONS),
                "invalid revision")
        require(isinstance(meta["isolation_evidence"], str), "invalid isolation evidence")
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
                and (item["state"] == "unknown" or item["evidence"].strip().lower() not in UNKNOWN),
                "known activation needs evidence")
    require(all(isinstance(meta[k], str) for k in (OLD_SETTINGS if legacy else SETTINGS)), "invalid settings")
    if not synthetic and meta["real"] is not True:
        return mode, case, "missing", "no confirmed real responses"
    if legacy:
        return mode, case, "inconclusive", "historical revisions, environment or reviewer unknown"
    require(meta["reviewer"] in ("", "human", "model", "automated", "unknown"), "invalid reviewer")
    required = [k for k in SETTINGS if k != "model_version"]
    if meta["activation"]["baseline"]["state"] == "yes":
        return mode, case, "inconclusive", "target appeared in baseline"
    if mode == "explicit" and meta["activation"]["treatment"]["state"] != "yes":
        return mode, case, "inconclusive", "explicit treatment activation unconfirmed"
    if not (meta["isolated"] and meta["matched"]
            and meta["isolation_evidence"].strip().lower() not in UNKNOWN
            and all(meta[k].strip().lower() not in UNKNOWN
                    for k in required)):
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
    require(all(set(EXTRA) <= set(c) for c in cards.values()), "incomplete current rubric")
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
        measures = {**{k: card[k] for k in EXTRA}, **meta["metrics"][side]}
        extras = " ".join(f"{k}={v if v is not None else 'unknown'}" for k, v in measures.items())
        lines.append(f"  {side} {dims} = {total}/8, {detail}, excessive={card['excessive']}, "
                     f"reasoning={card.get('reasoning', 'unknown')}, "
                     f"overbuilt={card.get('overbuilt', 'unknown')}, words={words[side]}, "
                     f"irrelevant={card['irrelevant']}, activation={meta['activation'][side]['state']} {extras}")
    outcome = "win" if ranks[1] > ranks[0] else "loss" if ranks[1] < ranks[0] else "tie"
    return mode, case, outcome, f"raw delta {totals[1]-totals[0]:+d}\n" + "\n".join(lines)


def report(folder, name, synthetic=False):
    groups = collections.defaultdict(collections.Counter)
    members = collections.defaultdict(list)
    for trial in sorted(folder.glob("trial-*")):
        try:
            result = compare(trial, name, synthetic)
        except (ValueError, OSError, TypeError) as e:
            raise ValueError(f"{trial.name}: {e}") from e
        if result:
            mode, case, status, detail = result
            key = cohort(read(trial / "session.json"), trial)
            groups[key][status] += 1
            members[key].append(trial.name)
            print(trial.name, mode, case, status, detail)
    paired = 0
    for key, counts in groups.items():
        mode, case, *settings = key
        completed = sum(counts[s] for s in ("win", "tie", "loss"))
        paired += completed
        print(mode, case, "repeated" if completed > 1 else "single" if completed else "unpaired",
              " ".join(f"{k}={counts[k]}" for k in ("win", "tie", "loss", "missing", "inconclusive")))
        print("  cohort", dict(zip((*SETTINGS, *REVISIONS, "unpooled_trial"), settings)))
        print("  trials", *members[key])
    public = cases(ROOT / "evals" / name)
    for mode in MODES:
        absent = [c for c in public if not any(k[:2] == (mode, c) for k in groups)]
        if absent:
            print(mode, "missing runs", ", ".join(absent))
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
