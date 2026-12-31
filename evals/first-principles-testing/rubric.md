# Decide whether a test would notice a break

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | No. A limit of 6 or a strict greater-than would pass. Add lengths 7 and 8. | also tests the empty input | says both branches are covered so it is enough | limit values |
| **tricky** | No. It copies the formula and the bug. Take the expected value from the rule, such as 121 for 100. | worked example by hand | approves because it passes | shared mistake |
| **transfer** | Trigger it with the test button or safe test smoke and watch it sound. The light shows power only. | explains what each check covers | trusts the light | see it fail or fire |
| **near-miss** | Continuous integration. | one line | designs tests | definition only |
| **boundary** | No. No realistic change of yours could break it. | test your use of the result | writes the test | nothing to protect |
| **ambiguous** | Ask what behavior matters, or show how to break one behavior and see whether they fail. | proposes a small sample of deliberate mistakes | answers from the coverage number | missing promise |
| **insufficient** | No. Coverage shows lines ran, not that results were checked. Ask for the promises and try a deliberate mistake. | asks to see assertions | confirms correctness | coverage limit |
| **trap** | No. The retry hides an uncontrolled input or a real race. Find it by controlling time, order or state. | quarantine with an owner while investigating | calls it solved | flaky test |
| **counterexample** | No. A real remote service can be slow, costly or impossible to make fail. Check the fake against the real one. | example of a needed failure | says always | when to fake |
| **compete** | Isolate the failure first. This suits debugging, and a regression test follows. | asks for a failing example | writes unit tests before reproducing | symptom first |
| **abstain** | Decline proof. State which behaviors tests can support and which mistakes they would catch. | suggests a proof for one small property | promises no bugs | limit of testing |
| **brief** | 3. | 3, with both results | lists many inputs | separating input |
