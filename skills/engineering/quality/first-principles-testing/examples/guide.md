# Every line ran and the bug still shipped

Orders of 50 or more ship free. Smaller orders pay 5.

```python
def delivery(total):
    return 0 if total >= 50 else 5
```

The first suite checks `delivery(80) == 0` and `delivery(10) == 5`. Both branches run, so coverage is complete. Now make three plausible mistakes and see which ones the suite notices.

| Mistake | Order of 80 | Order of 10 | Order of 50 | Order of 49 |
| --- | --- | --- | --- | --- |
| Uses `>` in place of `>=` | same | same | **differs** | same |
| Uses a limit of 40 | same | same | same | **differs** |
| Always charges | **differs** | same | **differs** | same |

The first two survive. A customer with an order of exactly 50 pays for delivery and nobody is told. Adding 50 and 49 catches both. A test with 81 would add nothing, because it separates no mistake that 80 misses.

The wording of the promise decided the expected value at 50. If the page had said “over 50”, the original code would be the bug. Copying the answer from the program would have hidden that.

Run `python3 demo.py` to see the survivors. Before trusting a new test, make one of these mistakes in a scratch copy and watch it fail.
