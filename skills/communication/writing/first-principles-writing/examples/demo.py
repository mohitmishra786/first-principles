"""Check a shorter draft against facts listed before the cut.

Each fact has wordings that count as keeping it. Matching words cannot prove
that the meaning survived, so read the draft as well.
"""
import re

FACTS = {
    "who acts": ["Dana"],
    "deadline": ["Friday"],
    "how many wait": ["three"],
    "limit": ["200"],
    "date": ["14 March"],
    "date is uncertain": ["may ship", "might ship"],
    "date is unconfirmed": ["not confirmed", "unconfirmed"],
}
TEMPTING = ("The refund fix ships on 14 March. Refunds over 200 need approval, "
            "and three are waiting.")
FAITHFUL = ("Dana, please approve the three waiting refunds by Friday. Until the payment "
            "company ships its fix, you have to approve every refund over 200 by hand. "
            "They say it may ship on 14 March. We have not confirmed that.")


def missing(facts, draft):
    text = " ".join(draft.split()).casefold()
    return [name for name, wordings in facts.items()
            if not any(re.search(rf"\b{re.escape(w.casefold())}\b", text) for w in wordings)]


if __name__ == "__main__":
    print("tempting cut loses:", ", ".join(missing(FACTS, TEMPTING)))
    print("faithful cut loses:", ", ".join(missing(FACTS, FAITHFUL)) or "nothing listed")
