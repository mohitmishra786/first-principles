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

## Independent checks and next steps

- Python 3.12, GCC 14.2 and rustc 1.101 passed the strict suite locally.
  Hiding both compilers produced two explicit skips in default mode and two
  failures in strict mode. The [workflow](.github/workflows/check.yml) runs
  the strict command. Check the Actions result for the exact commit separately.
- Skills CLI 1.12.2 on Node 24 listed exactly the four catalog names with
  `npx skills add . --list`. The [installation steps](README.md) copied
  only C into a temporary Codex project's .agents/skills directory.
  Other clients and actual selection remain unverified.
- No independent, isolated baseline or treatment responses were available.
  `python3 tools/eval.py report --skill first-principles-reading-c` has
  no paired model results. Tests of scoring used synthetic data only.
- Next run a [manual C pair](evals/README.md) on the pointer reassignment
  transfer case, then the formatting near miss in routing mode. Revise the
  example or trigger if the review reveals a concrete failure. For Wave 2,
  first test whether a counterexample removes an assumed constraint that the
  engineering skills leave unchallenged.
