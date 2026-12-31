"""Which plausible mistakes does a set of checks fail to notice?"""


def delivery(total):
    return 0 if total >= 50 else 5


MISTAKES = {
    "limit excluded": lambda total: 0 if total > 50 else 5,
    "wrong limit": lambda total: 0 if total >= 40 else 5,
    "always charges": lambda total: 5,
}
# Expected values come from the promise "orders of 50 or more ship free".
FIRST = {80: 0, 10: 5}
BETTER = FIRST | {50: 0, 49: 5}


def passes(program, checks):
    return all(program(given) == expected for given, expected in checks.items())


def survivors(checks, mistakes=MISTAKES):
    if not passes(delivery, checks):
        raise ValueError("the checks reject the intended program")
    return [name for name, program in mistakes.items() if passes(program, checks)]


if __name__ == "__main__":
    print("first suite misses:", ", ".join(survivors(FIRST)))
    print("better suite misses:", ", ".join(survivors(BETTER)) or "none of these")
