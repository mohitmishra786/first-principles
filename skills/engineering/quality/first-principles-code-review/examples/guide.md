# An optional page size changes meaning

Contract for this example — a missing page size (None) selects 25. Zero requests a count without rows. Assume validated nonnegative integers or None. The patch replaces an explicit absence check with a truth test.

**Blocking finding at [proposed.py, line 2](proposed.py).** A count-only caller requesting zero now receives a page size of 25. Python treats both zero and None as false. The [base](base.py) distinguishes them, so the patch could return rows the caller deliberately skipped. Restore the explicit None test.

Run `python3 demo.py` here. The [comparison](demo.py) shows agreement for None and 1. For a regression test against the proposed function, run `python3 -c "import proposed; assert proposed.page_size(0) == 0"`. Expect an AssertionError until fixed. Merely checking a positive size misses the regression.

See [Python truth values](https://docs.python.org/3/library/stdtypes.html#truth-value-testing). No production caller or real incident is implied.
