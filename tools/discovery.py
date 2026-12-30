"""Optional npm integration check, separate from the offline test command."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from check import ROOT, inventory, isolated, package, require

VERSION = "1.12.2"


def verify_project(project, installed):
    for path in project.rglob("*"):
        if path.relative_to(project).parts[0] == ".git":
            continue
        require(not path.is_symlink(), "linked installation path")
        if path.is_file() and path != project / "skills-lock.json":
            require(any(path.is_relative_to(leaf) for leaf in installed),
                    "file outside selected skills")


def verify_copy(source, dest):
    package(dest)

    def files(folder):
        return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*")
                if p.is_file() and "__pycache__" not in p.parts}

    require(not dest.is_symlink() and files(source) == files(dest)
            and not list(dest.rglob("__pycache__")), f"copy differs: {dest.name}")


def main():
    leaves = inventory(ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", choices=leaves)
    parser.add_argument("--github", action="store_true",
                        help="Compare an authenticated private main install to this checkout")
    parser.add_argument("--matrix", action="store_true", help="Also install multiple skills and clients")
    args = parser.parse_args()
    selected = args.skill
    for leaf in leaves.values():
        package(leaf)
    source = "https://github.com/mohitmishra786/first-principles.git" if args.github else str(ROOT)
    cli = ["skills"] if shutil.which("skills") else ["npx", "--yes", f"skills@{VERSION}"]

    def invoke(cwd, *args):
        result = subprocess.run([*cli, *args], cwd=cwd, text=True, timeout=90,
                                env=dict(os.environ, DISABLE_TELEMETRY="1", NO_COLOR="1",
                                         npm_config_ignore_scripts="true", npm_config_audit="false"),
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        require(result.returncode == 0, f"skills CLI exited with status {result.returncode}")
        return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", result.stdout)

    version = invoke(ROOT, "--version").strip()
    require(version == VERSION, f"expected skills {VERSION}")
    listing = invoke(ROOT, "add", source if args.github else ".", "--list")
    names = re.findall(r"^[│ \t]*([a-z0-9]+(?:-[a-z0-9]+)*)[ \t]*$", listing, re.M)
    require(sorted(names) == sorted(leaves), "unexpected skills listing")
    print(f"PASS skills {version} listed {len(names)} catalog entries")
    for name in [selected] if selected else leaves:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=project, check=True, timeout=10)
            invoke(project, "add", source, "--skill", name, "-a", "codex", "--copy", "-y")
            dest = project / ".agents/skills" / name
            verify_project(project, {dest})
            require(list(project.rglob("SKILL.md")) == [dest / "SKILL.md"] and not dest.is_symlink(),
                    f"unexpected installation for {name}")
            verify_copy(leaves[name], dest)
            isolated(dest)
            print("PASS isolated Codex copy", name)

    if args.matrix:
        names = list(leaves)
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=project, check=True, timeout=10)
            invoke(project, "add", source, "--skill", *names, "-a", "codex", "opencode",
                   "claude-code", "cursor", "--copy", "-y")
            roots = [project / base / "skills" for base in (".agents", ".claude")]
            expected = {base / name / "SKILL.md" for base in roots for name in names}
            verify_project(project, {p.parent for p in expected})
            require(set(project.rglob("SKILL.md")) == expected, "unexpected client layout")
            for dest in expected:
                verify_copy(leaves[dest.parent.name], dest.parent)
            print("PASS multiple skills, shared .agents and Claude Code copies", len(expected))



if __name__ == "__main__":
    main()
