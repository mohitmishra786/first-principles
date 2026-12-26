# Delivery checklist

Base verified locally and in [Actions](https://github.com/mohitmishra786/first-principles/actions/runs/51988840989) at `266d49f` on feature/wave-1. Delivery branch is feature/waves-2-4. Each checked skill includes its rubric, a worked example, boundary and transfer checks, isolated installation and strict regression run.

- [x] Wave 1 recheck, 14 passed
- [x] thinking
- [x] research
- [x] learning
- [x] code-reading
- [x] codebase-understanding
- [x] system-design
- [x] debugging
- [x] optimization
- [x] code-review
- [x] Behavioral evaluation and limitations
- [x] Full review, documentation and clean checkout
- [x] Push and check hosted CI

Current state — all four waves complete. The full implementation passed
[Actions](https://github.com/mohitmishra786/first-principles/actions/runs/51991896601)
at `3458575`. The catalog and full tree at `5eff971` passed the clean-clone
suite and 13 isolated installs. The [delivery run](https://github.com/mohitmishra786/first-principles/actions/runs/51992095794)
at `9617510` passed and warned about the old checkout runtime. The workflow
now pins checkout v7.0.1 for Node.js 24 with credential persistence disabled.
Use `git rev-parse HEAD` and `gh run list --commit "$(git rev-parse HEAD)"`
to identify the delivery commit and its [hosted result](https://github.com/mohitmishra786/first-principles/actions?query=branch%3Afeature%2Fwaves-2-4).

No implementation work remains. The open evidence gap is independent
human-scored review. With isolated, authenticated sessions available, the
exact first action is `python3 tools/eval.py prepare --skill first-principles-reading-c --case transfer`.
Follow the [review procedure](evals/README.md) and keep routing trials separate.

## Evidence by checkpoint

Each line records the previous verified revision and the check on the changes
in that commit. Use `git log -1 -- PROGRESS.md` for the most recent checkpoint.
The strict command is `python3 tools/check.py --all --strict`. Each new leaf
also runs `python3 tools/check.py --skill first-principles-NAME --strict` and
`python3 tools/discovery.py --skill first-principles-NAME`.

Independent CLI attempts failed with HTTP 401. Treat any text-only pilot as
exploratory. No confirmed automatic selection or human-scored pairs yet.

- **thinking** after 8adc4e7 · focused 5 passed · CLI copy passed · 17 PASS | 0 FAIL | 0 SKIP

- **research** after f9751eb · focused 5 passed · CLI copy passed · 20 PASS | 0 FAIL | 0 SKIP

- **learning** after bdcbdc7 · focused 5 passed · CLI copy passed · 23 PASS | 0 FAIL | 0 SKIP

- **code-reading** after 9b39cb0 · focused 5 passed · CLI copy passed · 26 PASS | 0 FAIL | 0 SKIP

- **codebase-understanding** after cb14dc3 · focused 5 passed · CLI copy passed · 29 PASS | 0 FAIL | 0 SKIP

- **system-design** after ef73d4f · focused 5 passed · CLI copy passed · 32 PASS | 0 FAIL | 0 SKIP

- **debugging** after a9d000f · focused 5 passed · CLI copy passed · 35 PASS | 0 FAIL | 0 SKIP

- **optimization** after d88bc2c · focused 5 passed · CLI copy passed · 38 PASS | 0 FAIL | 0 SKIP

- **code-review** after 821c374 · focused 5 passed · CLI copy passed · 41 PASS | 0 FAIL | 0 SKIP

- **Review** after 009a22a · [CI passed](https://github.com/mohitmishra786/first-principles/actions/runs/51991257297). Reproduced the bytecode packaging failure and unchecked root links. Both regressions now pass. All 13 external documentation URLs responded with HTTP 200, with referenced fragments present where specified.

- **Behavioral checks** after 96ffc52 · 104 prompt and mode combinations verified across 13 leaves. Separate reasoning and complexity ratings preserve legacy totals. One fresh-context metadata exercise matched 37 of 39 intended selections and avoided all 13 excluded targets. A second reading of the ambiguous cases motivated more precise descriptions.

- **Refinement** after 5e24a56 · all nine intentionally altered examples were detected after adding a list probe to optimization. The repeated description exercise selected all 39 intended targets and avoided all 13 excluded targets. The prompt set was reused. See [limitations](STATUS.md).
