"""Keep the slides a conclusion rests on. Times are in minutes."""

REQUEST = "We should release one week later"
TALK = {
    REQUEST: (1, ["The bug corrupts saved drafts", "The fix needs a week of testing"]),
    "The bug corrupts saved drafts": (2, []),
    "The fix needs a week of testing": (2, ["A one-day test missed this bug"]),
    "A one-day test missed this bug": (1, []),
    "Our team grew this year": (3, []),
    "The new design is popular": (3, []),
}


def needed(talk, conclusion):
    """Every claim the conclusion rests on, directly or through another claim."""
    keep, waiting = set(), [conclusion]
    while waiting:
        claim = waiting.pop()
        if claim not in talk:
            raise ValueError(f"nothing in the talk supports: {claim}")
        if claim not in keep:
            keep.add(claim)
            waiting += talk[claim][1]
    return keep


def minutes(talk, claims):
    return sum(talk[claim][0] for claim in claims)


if __name__ == "__main__":
    core = needed(TALK, REQUEST)
    print("full talk:", minutes(TALK, TALK), "minutes")
    print("needed:", minutes(TALK, core), "minutes")
    for claim in TALK:
        if claim not in core:
            print("can go:", claim)
