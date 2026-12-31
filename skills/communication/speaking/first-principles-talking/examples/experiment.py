"""A question earns its place when some answer would change what you do."""

# What might be true for a colleague who missed two deadlines, and what would help.
SITUATIONS = {
    "did not know the date": {"knew the date": "no", "says it is fine": "yes",
                              "help": "confirm dates in writing"},
    "too much other work": {"knew the date": "yes", "says it is fine": "yes",
                            "help": "drop a task"},
    "stuck and embarrassed": {"knew the date": "yes", "says it is fine": "yes",
                              "help": "work on it together"},
}


def plans_by_answer(question, situations=SITUATIONS):
    """Group the helpful actions by the answer you would hear."""
    groups = {}
    for name, facts in situations.items():
        answer = name if question == "what got in the way" else facts[question]
        groups.setdefault(answer, set()).add(facts["help"])
    return groups


def could_change_plan(question):
    plans = list(plans_by_answer(question).values())
    return any(a != b for a in plans for b in plans)


# Everyone says yes to "is everything fine", so the answer teaches nothing.
assert not could_change_plan("says it is fine")
assert could_change_plan("knew the date")
# A closed question separates one situation. An open one can separate all three.
assert max(map(len, plans_by_answer("knew the date").values())) == 2
assert max(map(len, plans_by_answer("what got in the way").values())) == 1
# Acting on the first guess helps in only one of three situations.
guess = "drop a task"
assert sum(facts["help"] == guess for facts in SITUATIONS.values()) == 1
print("Ask what got in the way before deciding what would help.")
