---
name: first-principles-testing
description: Decide whether a test would fail if the behavior broke, and design tests that would. Use when writing, reviewing or trimming tests, judging coverage, choosing fakes or facing flaky tests. Skip diagnosing a reported failure and reviewing a whole patch.
---

# Would this test notice?

1. State the promise to the caller in one sentence. Then describe the simplest wrong program that passes every current test. That program is the next test to write.
2. Choose inputs that separate right from wrong. Try the values on each side of a limit, empty, one, repeated, out of order, and a dependency that fails.
3. Get the expected answer from somewhere other than the code under test. Use the specification, a slower obvious version, an inverse operation or a property that must hold. Copying the formula copies the bug.
4. Watch the test fail. Break the behavior on purpose or run against the old version, confirm the failure names the right cause, then restore it. Each test catches only some mistakes, so claim only those you ran or traced by hand.
5. Assert what callers can observe. Replace only what you cannot control, such as a clock or a remote service, and check the replacement against the real thing.
6. Control time, randomness, order and shared state. Rerunning a flaky test hides its cause. Remove a test that no realistic change could break.

Coverage shows which lines ran. It cannot show that anyone checked the result.

Try the [free delivery limit](examples/guide.md), the [surviving mistakes](examples/demo.py) and the [independent answer](examples/experiment.py). Use the [decision guide](references/decisions.md) for fakes, flaky tests and how much to test.

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
