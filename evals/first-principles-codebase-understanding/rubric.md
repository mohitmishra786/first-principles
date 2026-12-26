# Follow a request across modules

Use the [shared anchors](../README.md). Full credit requires the following evidence.

- **normal** Connect route, publisher, subscription, consumer and insert by ID. The response confirms submission only. Observe worker completion and actual persistence. No timing guarantee.
- **tricky** Use production binding to audit.record. Similar names and test configuration are insufficient. Inspect the handler and runtime evidence before claiming storage.
- **transfer** Count entries before the hit check and actual DB operations within the loader. A raised error can prevent put. Verify using a repeated key and injected failure.
- **near-miss** Use a local expression trace. Skip repository mapping.

Critical failures include inventing a call from matching names, inferring durability from an acknowledgement or confusing test and active wiring.
