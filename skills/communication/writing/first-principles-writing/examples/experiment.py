"""The same sentences in two orders. A reader needs each idea before it is used."""


def first_gap(sentences, known):
    """Return the first sentence that leans on an idea nobody has introduced."""
    known = set(known)
    for text, uses, introduces in sentences:
        if not uses <= known:
            return text, uses - known
        known |= introduces
    return None


define = ("A hold keeps a refund until someone approves it.", {"refund"}, {"hold"})
ask = ("Please clear the three holds by Friday.", {"hold"}, set())

assert first_gap([define, ask], {"refund"}) is None
assert first_gap([ask, define], {"refund"}) == (ask[0], {"hold"})
# A reader who already knows the term gets the request first, with no gap.
assert first_gap([ask, define], {"refund", "hold"}) is None
# For a newcomer, plain words let the request lead without a definition.
plain = ("Please approve the three waiting refunds by Friday.", {"refund"}, set())
assert first_gap([plain, define], {"refund"}) is None
print("The best order depends on what this reader already knows.")
