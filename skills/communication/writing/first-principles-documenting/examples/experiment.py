"""Follow the same setup steps on the author's machine and on a new one."""


def make_folder(machine):
    if "folder" in machine:
        raise FileExistsError("folder")
    machine.add("folder")


def ensure_folder(machine):
    machine.add("folder")


def write_settings(machine):
    if "folder" not in machine:
        raise FileNotFoundError("folder")
    machine.add("settings")


def start(machine):
    if "settings" not in machine:
        raise FileNotFoundError("settings")
    machine.add("running")


def follow(steps, machine):
    """Return the first step that fails, or None. The machine keeps its changes."""
    for step in steps:
        try:
            step(machine)
        except OSError:
            return step.__name__
    return None


undocumented = [write_settings, start]
author = {"folder"}
assert follow(undocumented, author) is None
assert follow(undocumented, set()) == "write_settings"

fixed = [make_folder, write_settings, start]
reader = set()
assert follow(fixed, reader) is None
# A reader who was interrupted starts again. The fixed guide now fails.
assert follow(fixed, reader) == "make_folder"

repeatable = [ensure_folder, write_settings, start]
for machine in (set(), {"folder"}, reader):
    assert follow(repeatable, machine) is None and "running" in machine
print("Works for the author, on a new machine and on a second try.")
