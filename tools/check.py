"""Offline checks for trusted project source. Evaluation data cannot specify commands."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
C = "first-principles-reading-c"
RUST = "first-principles-reading-rust"
RESEARCH = "first-principles-technical-research"
BUILD = "first-principles-building"
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
CORE = {"normal", "tricky", "transfer", "near-miss"}
CASES = CORE | {"boundary", "ambiguous", "insufficient", "trap", "counterexample",
                "compete", "abstain", "brief"}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def inventory(root):
    leaves = {}
    for folder, dirs, files in os.walk(root):
        here = Path(folder)
        if here == root:
            dirs[:] = [d for d in dirs if d not in {".git", ".runs", ".agents", ".local-cases"}]
        if here in (root / ".claude", root / ".cursor") and "skills" in dirs:
            dirs.remove("skills")
        if "SKILL.md" not in files:
            continue
        md = here / "SKILL.md"
        parts = md.relative_to(root).parts
        require(len(parts) == 5 and parts[0] == "skills", f"wrong layout: {md}")
        for part in parts[1:-1]:
            require(len(part) <= 64 and re.fullmatch(NAME, part), f"bad name: {part}")
        name = parts[-2]
        require(name not in leaves, f"duplicate: {name}")
        require(not any(p.is_symlink() for p in [md, *md.parents] if p.is_relative_to(root)),
                f"linked path: {name}")
        leaves[name] = md.parent
    readme = (root / "README.md").read_text()
    catalog = re.findall(r"\[([a-z0-9-]+)\]\((skills/[^)]+/SKILL.md)\)", readme)
    expected = [(n, (p / "SKILL.md").relative_to(root).as_posix()) for n, p in leaves.items()]
    for page in [*root.glob("*.md"), *(root / "evals").rglob("*.md")]:
        for link in re.findall(r"\]\(([^)]*)\)", page.read_text()):
            if not link.startswith(("https://", "http://")):
                target = (page.parent / link).resolve()
                require(not Path(link).is_absolute() and target.is_relative_to(root.resolve())
                        and target.is_file(), f"broken documentation link: {page.name} → {link}")
    require(leaves and sorted(catalog) == sorted(expected), "catalog mismatch")
    require(set(leaves) == set(CHECKS), "missing skill or example check")
    require(set(leaves) == {p.name for p in (root / "evals").iterdir() if p.is_dir()},
            "unmatched evaluation directory")
    return leaves


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON field")
    return obj


def cases(folder):
    prompts = json.loads((folder / "cases.json").read_text(), object_pairs_hook=unique_fields)
    require(isinstance(prompts, dict) and set(prompts) == CASES and
            all(isinstance(p, str) and p.strip() for p in prompts.values()),
            "missing or empty prompt")
    normalized = {" ".join(v.casefold().split()) for v in prompts.values()}
    require(len(normalized) == len(prompts), "duplicate evaluation prompt")
    dangling = ("what if all four", "explain this working list comprehension",
                "only explain how short-circuit evaluation works in this one boolean expression",
                "please diagnose why this code returns the wrong result before")
    require(not any(p.startswith(dangling) for p in normalized), "missing task context")
    key = (folder / "rubric.md").read_text()
    rows = [line.strip("|").split("|") for line in key.splitlines() if line.startswith("| **")]
    require(len(rows) == len(prompts) and {r[0].strip() for r in rows} ==
            {f"**{k}**" for k in prompts} and all(len(r) == 5 and
            all(v.strip() for v in r) for r in rows), "incomplete case rubric")
    return prompts


def catalog_cases(root):
    owners = {}
    for name in CHECKS:
        for key, prompt in cases(root / "evals" / name).items():
            value = " ".join(prompt.casefold().split())
            require(value not in owners, f"duplicate prompt {name}/{key} and {owners.get(value)}")
            owners[value] = (name, key)
    return len(owners)


def package(leaf):
    require(len(leaf.name) <= 64 and re.fullmatch(NAME, leaf.name), "bad leaf name")
    require(not leaf.is_symlink(), "linked leaf")
    # Check paths before reading Markdown or following resource links.
    paths = []
    for folder, dirs, files in os.walk(leaf):
        for name in dirs + files:
            path = Path(folder) / name
            require(not path.is_symlink(), "symlink in leaf")
            require(not name.startswith("."), "hidden resource in leaf")
        for name in files:
            path = Path(folder) / name
            require(path.is_file(), "non-regular resource")
            paths.append(path)
        if "__pycache__" in dirs:
            dirs.remove("__pycache__")
    notice = leaf / "LICENSE"
    require(notice in paths and notice.read_bytes() == (ROOT / "LICENSE").read_bytes(),
            "missing or changed license notice")
    body = (leaf / "SKILL.md").read_text()
    header = re.fullmatch(r"---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n(.+)", body, re.S)
    require(header and header[1] == leaf.name and header[3].strip(), "invalid frontmatter or body")
    desc = header[2]
    require(len(desc) <= 1024 and re.fullmatch(r"[A-Z][A-Za-z0-9 .,()/'-]*\.", desc)
            and desc.strip() == desc, "invalid description")
    examples, resources = set(), set()
    for path in paths:
        if path == notice:
            continue
        require(path.stat().st_size > 0, f"empty resource: {path.name}")
        require(path.name not in {"rubric.md", "cases.json", "AGENTS.md", "key.json"}
                and path.suffix in {".md", ".c", ".h", ".rs", ".py", ".csv"},
                f"unexpected file: {path.name}")
        if path != leaf / "SKILL.md":
            resources.add(path.resolve())
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]*)\)", path.read_text()):
                if link.startswith(("https://", "http://")):
                    continue
                dest = (path.parent / link).resolve()
                require(not Path(link).is_absolute() and dest.is_relative_to(leaf.resolve())
                        and dest.is_file(), f"broken or escaping link: {link}")
                if path.name == "SKILL.md":
                    examples.add(dest)
    files = {p.resolve() for p in paths if p.is_relative_to(leaf / "examples")}
    reference = leaf / "references" / "decisions.md"
    require(reference.is_file() and "https://" in reference.read_text(), "missing decision source")
    experiment = {C: "buffer.c", RUST: "ledger.rs"}.get(leaf.name, "experiment.py")
    require((leaf / "examples" / experiment).is_file(), "missing experiment")
    require(resources <= examples, "unlinked resource")
    require(files and files <= examples and any(p.suffix == ".md" for p in files),
            "missing or unlinked worked example")


def run(cwd, *args, negative=False, timeout=30):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    if not negative:
        require(result.returncode == 0, f"{args[0]} failed: {result.stderr[:800]}")
        return result.stdout.strip()
    return result


def output(cwd, expected, *cmd):
    got = run(cwd, *cmd)
    require(got == expected, f"expected {expected!r}, got {got!r}")


def check_c(d):
    compiler = next((c for c in ("cc", "gcc", "clang") if shutil.which(c)), None)
    if not compiler:
        raise Missing("need a C17 compiler")
    flags = (compiler, "-std=c17", "-Wall", "-Wextra", "-Wpedantic", "-Werror")
    run(d, *flags, "buffer.c", "-o", "buffer")
    output(d, "3 42", "./buffer")
    run(d, *flags, "swap.c", "-o", "swap")
    output(d, "distinct 7 2\nsame 7 2", "./swap")
    (d / "transfer.c").write_text("""
#include <assert.h>
static void redirect(int *a, int *b) { a=b; *a=4; }
static void write_two(int *p, int *q) { *p=3; *q=5; }
int main(void) {
    int x=2, y=8, *p=&x;
    redirect(p,&y);
    assert(p==&x && x==2 && y==4);
    write_two(p,p);
    assert(x==5);
}
""")
    run(d, *flags, "transfer.c", "-o", "transfer")
    run(d, "./transfer")


class Missing(Exception):
    pass


def rust_error(d, source, expected):
    result = run(d, "rustc", "--edition=2021", "--error-format=json", source, negative=True)
    errors = []
    for line in result.stderr.splitlines():
        msg = json.loads(line)
        if msg.get("level") == "error" and msg.get("spans"):
            errors.append((msg.get("code") or {}).get("code"))
    require(result.returncode == 1 and errors == [expected],
            f"expected only {expected}, got {errors}")


def check_rust(d):
    if not shutil.which("rustc"):
        raise Missing("need rustc supporting edition 2021 and captured format arguments")
    run(d, "rustc", "--edition=2021", "before.rs", "-o", "before")
    output(d, "tea\ntea!", "./before")
    run(d, "rustc", "--edition=2021", "ledger.rs", "-o", "ledger")
    output(d, "busy\n6", "./ledger")
    rust_error(d, "after.rs", "E0502")
    # The same body compiles until the holder of the borrow gains a destructor.
    run(d, "rustc", "--edition=2021", "holder.rs", "-o", "holder")
    output(d, "tea\ntea!", "./holder")
    source = d / "holder_drop.rs"
    source.write_text((d / "holder.rs").read_text() +
                      "\nimpl Drop for View<'_> {\n    fn drop(&mut self) {}\n}\n")
    rust_error(d, source.name, "E0502")
    source = d / "variation.rs"
    source.write_text('fn main(){let mut s=String::from("a");let r=&s;let t=r;'
                      'println!("{r}");s.push_str("b");println!("{t}");}')
    rust_error(d, source.name, "E0502")
    template = 'fn main(){let x=VALUE;let y=x;println!("{x} {y}");}'
    source.write_text(template.replace("VALUE", 'String::from("go")'))
    rust_error(d, source.name, "E0382")
    source.write_text(template.replace("VALUE", "7_i32"))
    run(d, "rustc", "--edition=2021", source.name, "-o", "variation")
    output(d, "7 7", "./variation")


def check_research(d):
    output(d, "5% hit | 10.5 ms read | 50.5 ms total | -1% saved\n"
           "10% hit | 10 ms read | 50 ms total | 0% saved\n"
           "20% hit | 9 ms read | 49 ms total | 2% saved",
           sys.executable, "-I", "cache_model.py")
    (d / "transfer.py").write_text("""
from cache_model import estimate
for cost, threshold in [(0, .60), (.5, .65)]:
    assert estimate(threshold, 10, 1, 40, cost)[1] == 45
    assert estimate(threshold - .01, 10, 1, 40, cost)[1] > 45
assert estimate(1, 10, 1, 40) == (1, 41)
assert estimate(0, 10, 1, 40) == (11, 51)
""")
    run(d, sys.executable, "-E", "-s", "transfer.py")


def check_build(d):
    run(d, sys.executable, "-E", "-s", "-m", "unittest", "test_jobs")
    (d / "transfer.py").write_text("""
from collections import deque
from jobs import Jobs

q = Jobs(3)
history = deque(maxlen=3)
for job in "ABCD":
    assert q.offer(job) is (job != "D")
    history.append(job)
assert [q.take() for _ in range(3)] == list("ABC")
assert [history.popleft() for _ in range(3)] == list("BCD")
""")
    run(d, sys.executable, "-E", "-s", "transfer.py")


def check_scenario(d):
    # Run shipped code alone before introducing the external acceptance test.
    run(d, sys.executable, "-E", "-s", "-B", "demo.py")
    slug = d.parent.name.removeprefix("first-principles-")
    shutil.copyfile(ROOT / "tools/scenarios" / f"{slug}.py", d / "_acceptance.py")
    run(d, sys.executable, "-E", "-s", "-B", "_acceptance.py")


SCENARIOS = (
    "code-review",
    "optimization",
    "debugging",
    "system-design",
    "codebase-understanding",
    "code-reading",
    "learning",
    "research",
    "thinking",
)
CHECKS = {C: check_c, RUST: check_rust, RESEARCH: check_research, BUILD: check_build}
CHECKS.update({f"first-principles-{slug}": check_scenario for slug in SCENARIOS})


def copy_leaf(leaf, destination):
    return shutil.copytree(leaf, destination, symlinks=True,
                           ignore=shutil.ignore_patterns("__pycache__"))


def isolated(leaf):
    package(leaf)
    with tempfile.TemporaryDirectory() as tmp:
        copy = copy_leaf(leaf, Path(tmp) / leaf.name)
        package(copy)
        CHECKS[leaf.name](copy / "examples")
        experiment = copy / "examples/experiment.py"
        if experiment.is_file():
            run(experiment.parent, sys.executable, "-E", "-s", "-B", experiment.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--all", action="store_true")
    choice.add_argument("--skill", choices=CHECKS)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    totals = {"PASS": 0, "FAIL": 0, "SKIP": 0}

    def check(label, action, *params):
        try:
            value = action(*params)
            state, detail = "PASS", ""
        except (ValueError, OSError, subprocess.SubprocessError, Missing) as exc:
            state = "SKIP" if isinstance(exc, Missing) and not args.strict else "FAIL"
            detail, value = f" ({exc})", None
        print(state, label + detail)
        totals[state] += 1
        return value

    leaves = check("layout + catalog", inventory, ROOT)
    if args.all:
        check("independent case catalog", catalog_cases, ROOT)
    for name in ([args.skill] if args.skill else CHECKS):
        if leaves:
            check(name + " package", package, leaves[name])
            check(name + " cases", cases, ROOT / "evals" / name)
            check(name + " isolated example + transfer", isolated, leaves[name])
    check("harness regressions", lambda: run(
        ROOT, sys.executable, "-m", "unittest", "discover", "-s", "tools", timeout=120))
    print(" | ".join(f"{n} {s}" for s, n in totals.items()))
    return int(bool(totals["FAIL"]))


if __name__ == "__main__":
    sys.exit(main())
