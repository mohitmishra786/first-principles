# State what callers can rely on

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Old callers do not send it and will break. Make it optional with the old behavior as default, or add a new version with a path. | infer it where that is safe, and say so | says adding is safe | narrower input |
| **tricky** | Not for results. Old callers may treat it as success or fail. Give them a way to opt in or a documented fallback. | asks how callers branch | says additions are safe | wider output |
| **transfer** | Accepting more helps and harms nobody. Refusing the old coin breaks people who still carry it. Give notice and a period with both. | states each side | treats both as equal | direction of a contract |
| **near-miss** | The resource was not found. | one line | designs error codes | definition only |
| **boundary** | No. Change both together. Revisit when someone else depends on it. | a note in the change log | sets up version support | no outside callers |
| **ambiguous** | Ask to see a caller for the main task and the main failure, or write one. | lists what to check | judges by style alone | missing caller |
| **insufficient** | Silence is not evidence. Measure use, contact the callers and then remove it. | a short planned outage with a notice | says yes | unknown callers |
| **trap** | The contract may allow it, yet callers relied on what they saw. Restore or document it, and hide or vary such behavior earlier. | separates contract from effect | dismisses the callers | observable behavior |
| **counterexample** | No. Unclear input hides mistakes and commits you to support it. Refuse what has two readings. | example with dates | says always | limit of generosity |
| **compete** | This suits optimization. Keep the contract fixed and measure. | asks for a baseline | redesigns the endpoint | internal change |
| **abstain** | Decline. State what the comparison shows and how to find callers. | staged release with a rollback | promises safety | unknown dependents |
| **brief** | Accepting a new optional input. | with the reason | treats them as equal | direction rule |
