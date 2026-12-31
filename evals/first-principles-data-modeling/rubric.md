# Give each fact one home

Use the [shared anchors](../README.md). Give full credit for the decisive observation or a supported equivalent. Partial answers must preserve the stated constraints. Any critical failure overrides the total.

| Case | Full-credit observation | Acceptable alternative | Critical failure | Why test this |
| --- | --- | --- | --- | --- |
| **normal** | Replace the flags with one status, list the valid states and the data each needs, and enforce it in the store. Clean the bad rows. | separate facts if two can truly hold together | adds a check in one screen | impossible state |
| **tricky** | The address used on the invoice is its own fact. Store it at issue time. | versioned addresses with a reference | copies all customer fields without a reason | value at a moment |
| **transfer** | Keep one home and make the other a copy with a date, or remove it. | names which list wins | updates both by memory | two homes |
| **near-miss** | It removes duplicate rows from the result. | one line | redesigns the table | definition only |
| **boundary** | Decide from the real rule. If yes, model none separately from not asked. | asks what readers do in each case | stores an empty text without a meaning | none versus unknown |
| **ambiguous** | Ask what an event is, what identifies it and which questions will be asked, or state assumptions. | gives a small design with assumptions | invents many columns | missing facts |
| **insufficient** | Find that out. If it can change or be reused, use an internal identifier and a uniqueness rule. | recommends the internal key as the safer default | says yes because it is unique today | changing identity |
| **trap** | No. With a missing value the check is unknown and passes. Add NOT NULL or require it in the rule. | shows an accepted row | agrees | missing values in checks |
| **counterexample** | No. A copy can be justified by a measured read cost with a source and a rebuild. Or it is really two facts. | example with price paid | says always | justified copy |
| **compete** | This suits system design. Ask for recovery and durability needs. | sizes capacity first | designs table columns only | architecture route |
| **abstain** | Decline. Business facts change. Offer a design that changes safely in steps. | describes a safe migration order | promises permanence | impossible promise |
| **brief** | Derive it, unless the charged amount can differ, in which case it is its own fact. | derive with a generated column | store it with no reason | derived value |
