# Reconstruct persistence boundaries and replay paths

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Connect route, publisher, subscription, consumer and insert by ID. The response confirms submission only. Observe worker completion and actual persistence. No timing guarantee. | diagram with checkpoints | equates 202 and commit | ack boundary |
| **tricky** | Use production binding to audit.record. Similar names and test configuration are insufficient. Inspect the handler and runtime evidence before claiming storage. | inspect runtime binding | claims storage from test setup | configuration |
| **transfer** | Count entries before the hit check and actual DB operations within the loader. A raised error can prevent put. Verify using a repeated key and injected failure. | measure physical reads separately | counts every hit as DB read | probe placement |
| **near-miss** | Use a local expression trace. Skip repository mapping. | False skips probe | executes probe | local expression |
| **boundary** | One row. Other effects require separate checks. | trace duplicate conflict | guarantees single external email | idempotency scope |
| **ambiguous** | Inspect effective flags and registration for the deployed revision. | probe a correlated request | trusts diagram alone | stale docs |
| **insufficient** | No. Check sampling, propagation and queue plus database evidence. | controlled trace with known ID | asserts absence from missing span | observability gap |
| **trap** | No committed row from this transaction. | explain statement snapshot | treats flush as commit | visibility |
| **counterexample** | A shared schema or routing key changes both behaviors. | shared table contract | denies all coupling | hidden dependency |
| **compete** | Use system design and specify failure domains. | ask for durability objectives | claims existing wiring | architecture choice |
| **abstain** | Withhold file attribution. Ask for revision and route or trace. | describe a search strategy | fabricates path | source limits |
| **brief** | No, only acceptance for processing. | completion may still fail | guarantees a file | brief answer |
