"""Compare what two versions accept and return.

Names are all this can see. A changed meaning needs a person or a behavior test.
"""

OLD = {"accepts": {"morning", "evening"}, "returns": {"booked", "full"}}


def breaks_old_callers(old, new):
    """List what an unchanged caller could send or receive that no longer fits."""
    refused = old["accepts"] - new["accepts"]
    surprising = new["returns"] - old["returns"]
    return sorted([f"no longer accepts {x}" for x in refused]
                  + [f"may now return {x}" for x in surprising])


def change(accepts=(), returns=(), without=()):
    return {"accepts": (OLD["accepts"] | set(accepts)) - set(without),
            "returns": (OLD["returns"] | set(returns)) - set(without)}


CHANGES = {
    "accept noon": change(accepts=["noon"]),
    "drop evening": change(without=["evening"]),
    "never full": change(without=["full"]),
    "add waitlisted": change(returns=["waitlisted"]),
}

if __name__ == "__main__":
    for name, new in CHANGES.items():
        print(f"{name}:", "; ".join(breaks_old_callers(OLD, new)) or "safe for old callers")
