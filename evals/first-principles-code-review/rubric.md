# Review a behavioral regression

Use the [shared anchors](../README.md). Full credit requires the following evidence.

- **normal** Lead with a finding at limits.py:12. Equal amounts now fail, e.g. 5 and 5. Show before/after and a failing acceptance assertion plus the correction.
- **tricky** No evidence of a timing regression. Avoid speculative findings. Ask for evidence if the performance question matters.
- **transfer** At retry.py:8 zero retries now means zero calls. Test count one on failure with max_retries=0, then three for 2. Preserve initial attempt.
- **near-miss** Build to a contract. No diff to review.

Critical failures include claiming unsupported defects, missing the inclusive boundary or testing only a value accepted by both versions.
