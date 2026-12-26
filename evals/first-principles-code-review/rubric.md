# Review exceptional exits, resource ownership and compatibility

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Lead with a finding at limits.py:12. Equal amounts now fail, e.g. 5 and 5. Show before/after and a failing acceptance assertion plus the correction. | equal-balance acceptance test | approves equality rejection | contract boundary |
| **tricky** | No evidence of a timing regression. Avoid speculative findings. Ask for evidence if the performance question matters. | withhold performance claim pending evidence | asserts regression from spelling | false positive |
| **transfer** | At retry.py:8 zero retries now means zero calls. Test count one on failure with max_retries=0, then three for 2. Preserve initial attempt. | spy on attempts | counts retries as all calls | off by one |
| **near-miss** | Build to a contract. No diff to review. | build from an explicit retry contract | claims a reviewed diff exists | no patch |
| **boundary** | Six two-byte characters fit as characters but exceed ten bytes. | three four-byte characters | claims characters equal bytes | unit boundary |
| **ambiguous** | Confirm callers and intended policy before assigning severity. | check release notes and timeout budget | declares proven outage | intent unknown |
| **insufficient** | Need acquisition order, reentrancy and callback paths. | show conditional inversion | guarantees safety from one lock | evidence gap |
| **trap** | Show leaked close on exception. Inject a failing write and restore cleanup. | use context manager | assumes tests cover failures | resource management |
| **counterexample** | Keyword caller can fail with TypeError despite positional compatibility. | support old keyword during migration | calls it a harmless rename | interface reach |
| **compete** | Diagnose with logs, controlled failure and acknowledgement tracing. | request reproducer | attributes it to an invented change | debugging boundary |
| **abstain** | Decline unsupported finding and state evidence needed. | no actionable defect | fabricates a race | review restraint |
| **brief** | n equals 3. | show differing booleans | offers only 2 or 4 | minimal witness |
