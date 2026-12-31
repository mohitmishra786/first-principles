from demo import CHANGES, OLD, breaks_old_callers

results = {name: breaks_old_callers(OLD, new) for name, new in CHANGES.items()}
assert results == {
    "accept noon": [],
    "drop evening": ["no longer accepts evening"],
    "never full": [],
    "add waitlisted": ["may now return waitlisted"],
}
assert breaks_old_callers(OLD, OLD) == []
# A rollback is a change too. Going back reverses each verdict.
assert breaks_old_callers(CHANGES["accept noon"], OLD) == ["no longer accepts noon"]
assert breaks_old_callers(CHANGES["add waitlisted"], OLD) == []
# Known limit: the same names with a new meaning look identical.
assert breaks_old_callers(OLD, {k: set(v) for k, v in OLD.items()}) == []
