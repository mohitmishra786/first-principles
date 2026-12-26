# Delivery checklist

Base verified locally and in [Actions](https://github.com/mohitmishra786/first-principles/actions/runs/51988840989) at `266d49f` on feature/wave-1. Work continues on feature/waves-2-4. Each checked skill includes its rubric, a worked example, boundary and transfer checks, isolated installation and strict regression run.

- [x] Wave 1 recheck, 14 passed
- [ ] thinking
- [ ] research
- [ ] learning
- [ ] code-reading
- [ ] codebase-understanding
- [ ] system-design
- [ ] debugging
- [ ] optimization
- [ ] code-review
- [ ] Behavioral evaluation and limitations
- [ ] Full review, documentation and clean checkout
- [ ] Push and check hosted CI

Current state — Wave 1 verified. Next action — test the supposed capacity constraint.

## Evidence by checkpoint

Each line records the previous verified revision and the check on the changes
in that commit. Use `git log -1 -- PROGRESS.md` for the most recent checkpoint.
The strict command is `python3 tools/check.py --all --strict`. Each new leaf
also runs `python3 tools/check.py --skill first-principles-NAME --strict` and
`python3 tools/discovery.py --skill first-principles-NAME`.

Independent CLI attempts failed with HTTP 401. Treat any text-only pilot as
exploratory. No confirmed automatic selection or human-scored pairs yet.
