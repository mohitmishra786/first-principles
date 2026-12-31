"""A path check that compares text, against one that compares folders."""
import os
import tempfile
from pathlib import Path


def text_check(root, name):
    return os.path.normpath(os.path.join(root, name)).startswith(str(root))


def folder_check(root, name):
    """Resolve links and dots first, then ask whether the target is inside."""
    root = Path(root).resolve()
    return (root / name).resolve().is_relative_to(root)


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()
    public, private = base / "files", base / "files-private"
    public.mkdir()
    private.mkdir()
    (private / "pay.txt").write_text("invented")
    (public / "menu.txt").write_text("soup")

    # Both agree on an ordinary file and on an obvious climb out.
    for check in (text_check, folder_check):
        assert check(public, "menu.txt")
        assert not check(public, "../elsewhere.txt")
    # The neighboring folder shares a prefix, so the text check lets it through.
    neighbor = "../files-private/pay.txt"
    assert text_check(public, neighbor) and not folder_check(public, neighbor)
    # A link inside the folder can point outside it.
    os.symlink(private, public / "shortcut")
    assert text_check(public, "shortcut/pay.txt")
    assert not folder_check(public, "shortcut/pay.txt")
print("Compare resolved folders. Text that looks inside may lead outside.")
