"""Run the examples in a page against the code it describes."""
import doctest

PAGE = """
Search returns the first matches.

>>> len(search(range(100)))
10
>>> len(search(range(100), limit=3))
3
"""


def search(items, limit=10):
    return list(items)[:limit]


def changed_search(items, limit=25):
    return list(items)[:limit]


def stale_examples(page, **names):
    """Count examples whose real output differs from the page."""
    test = doctest.DocTestParser().get_doctest(page, names, "page", None, 0)
    if not test.examples:
        raise ValueError("the page has no examples to check")
    runner = doctest.DocTestRunner(verbose=False)
    return runner.run(test, out=lambda text: None).failed


if __name__ == "__main__":
    print("current code, stale examples:", stale_examples(PAGE, search=search))
    print("changed default, stale examples:", stale_examples(PAGE, search=changed_search))
