# Local evidence

Each row used the focused command and then `python3 tools/check.py --all --strict`
on the accumulated tree. Totals include package, case metadata, isolated
examples with transfer checks and the harness regression suite. No offline
checks skipped. Trigger exclusions and plausible wrong answers were reviewed
against the rubrics by the author. Automatic selection is unmeasured.

| Step | Focused command | Focused / accumulated pass | Observation |
| --- | --- | --- | --- |
| C | `python3 tools/check.py --skill first-principles-reading-c` | 5 / 5 | C17 distinct and aliased swaps, local redirect, ordered stores |
| Rust | `python3 tools/check.py --skill first-principles-reading-rust` | 5 / 8 | Rust 2021 output, E0502 including reference copy, E0382 versus i32 copy, syntax rejection |
| Research | `python3 tools/check.py --skill first-principles-technical-research` | 5 / 11 | Synthetic 5%, 10%, 20%, endpoints, thresholds and wrong denominator |
| Building | `python3 tools/check.py --skill first-principles-building` | 5 / 14 | FIFO, rejection and drain, empty, capacity one, reuse, invalid size and rolling eviction |
