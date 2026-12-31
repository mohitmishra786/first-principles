# Choose what to test, fake and delete

## Where expected answers come from

| Source | Good for | Watch for |
| --- | --- | --- |
| The specification or a worked example by hand | Rules and limits | Wording that has two readings |
| A slow, obvious version | Algorithms on small inputs | Sharing a helper with the fast one |
| An inverse, such as save then load | Encoders and storage | Both sides making the same mistake |
| A property, such as “nothing is lost” | Many generated inputs | A property so weak that an empty result passes |
| A recorded output | Noticing change | Approving a recording nobody read |

The [experiment](../examples/experiment.py) needs two properties. Without “results stay apart”, returning the input unchanged would pass.

## Fakes

A fake encodes your belief about the real thing. If the real store raises an error for a missing key and the fake returns nothing, the suite stays green while production fails. Run one shared set of checks against both. Prefer the real component when it is fast and disposable, such as a temporary directory or a local database.

## Flaky tests

A test that sometimes fails is reporting an input you do not control. Look for real time, unordered results, shared files, leftover state, limited resources or a real race in the product. Fix the input, wait for a condition in place of a fixed sleep, and rerun many times under load. Quarantine only with an owner and an end date, since a quarantined test protects nothing.

## How much is enough?

Spend tests where a mistake is likely, costly or silent. Prefer the smallest scope that can show the failure. Wiring mistakes need a test across the real boundary. Passing tests support only the behavior they check, within the inputs tried.

Mistakes you invent are a sample too. A suite that catches all of them can miss one you did not imagine, and some changes to code alter no behavior at all.

Inozemtseva and Holmes, [Coverage Is Not Strongly Correlated with Test Suite Effectiveness](https://doi.org/10.1145/2568225.2568271), studied large Java programs. With suite size held fixed they found a low to moderate correlation. They recommend coverage for finding under-tested code and advise against using it as a target.
