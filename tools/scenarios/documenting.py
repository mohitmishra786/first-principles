from demo import PAGE, changed_search, search, stale_examples

assert stale_examples(PAGE, search=search) == 0
assert stale_examples(PAGE, search=changed_search) == 1
# Prose is not executed, so a wrong sentence beside a good example passes.
assert stale_examples("The default is 99.\n" + PAGE, search=search) == 0
# An error counts as stale. A page without examples proves nothing.
assert stale_examples(PAGE, search=lambda items: list(items)) == 2
try:
    stale_examples("Only prose here.", search=search)
except ValueError:
    pass
else:
    raise AssertionError("an unchecked page passed")
# Transfer to a page about a different function.
page = ">>> area(3, 4)\n12\n"
assert stale_examples(page, area=lambda w, h: w * h) == 0
assert stale_examples(page, area=lambda w, h: w + h) == 1
