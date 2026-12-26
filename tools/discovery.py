"""Optional npm integration check, separate from the offline test command."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from check import ROOT, inventory, package, require

VERSION = "1.12.2"


def main():
    leaves = inventory(ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", choices=leaves)
    selected = parser.parse_args().skill
    cli = ["skills"] if shutil.which("skills") else ["npx", "--yes", f"skills@{VERSION}"]

    def invoke(cwd, *args):
        result = subprocess.run([*cli, *args], cwd=cwd, text=True, timeout=90,
                                env=dict(os.environ, DISABLE_TELEMETRY="1", NO_COLOR="1"),
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        require(result.returncode == 0, result.stdout[-800:])
        return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", result.stdout)

    version = invoke(ROOT, "--version").strip()
    require(version == VERSION, f"expected skills {VERSION}, got {version}")
    listing = invoke(ROOT, "add", ".", "--list")
    names = re.findall(r"^[│ \t]*([a-z0-9]+(?:-[a-z0-9]+)*)[ \t]*$", listing, re.M)
    require(sorted(names) == sorted(leaves), f"unexpected skills listing: {listing}")
    print(f"PASS skills {version} listed {len(names)} catalog entries")
    for name in [selected] if selected else leaves:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=project, check=True, timeout=10)
            invoke(project, "add", str(ROOT), "--skill", name, "-a", "codex", "--copy", "-y")
            dest = project / ".agents/skills" / name
            require(list(project.rglob("SKILL.md")) == [dest / "SKILL.md"] and not dest.is_symlink(),
                    f"unexpected installation for {name}")
            package(dest)
            for src in leaves[name].rglob("*"):
                if src.is_file() and "__pycache__" not in src.parts:
                    require(src.read_bytes() == (dest / src.relative_to(leaves[name])).read_bytes(),
                            f"copy differs: {src.name}")
            print("PASS isolated Codex copy", name)


if __name__ == "__main__":
    main()
