from demo import REQUEST, TALK, minutes, needed

core = needed(TALK, REQUEST)
assert minutes(TALK, TALK) == 12 and minutes(TALK, core) == 6
assert set(TALK) - core == {"Our team grew this year", "The new design is popular"}
# Indirect support counts. Dropping it leaves a claim with nothing under it.
assert "A one-day test missed this bug" in core
shorter = {k: v for k, v in TALK.items() if k != "A one-day test missed this bug"}
try:
    needed(shorter, REQUEST)
except ValueError:
    pass
else:
    raise AssertionError("cut a claim that another slide rests on")
# A different conclusion keeps different slides.
assert needed(TALK, "Our team grew this year") == {"Our team grew this year"}
