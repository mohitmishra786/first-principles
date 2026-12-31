from demo import FACTS, FAITHFUL, TEMPTING, missing

assert missing(FACTS, FAITHFUL) == []
assert missing(FACTS, TEMPTING) == ["who acts", "deadline", "date is uncertain",
                                    "date is unconfirmed"]
# An empty draft loses everything. Whole words matter, so 2000 is not 200.
assert missing(FACTS, "") == list(FACTS)
assert "limit" in missing(FACTS, FAITHFUL.replace("200", "2000"))
# Line breaks and case do not hide a fact.
assert missing({"deadline": ["by Friday"]}, "Reply BY\n  friday, please") == []
# Transfer: a wording from another domain, with a condition that must survive.
dose = {"amount": ["one tablet"], "condition": ["only if", "unless"]}
assert missing(dose, "Take one tablet at night.") == ["condition"]
# Known limit: matching words cannot see that this sentence reverses the request.
assert missing({"who acts": ["Dana"]}, "Dana already approved everything.") == []
