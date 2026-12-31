# Do slow deploys require microservices?

“Every deploy takes 50 minutes. We need microservices.” The numbers here are invented for practice.

**Outcome.** A merged change reaches users within 20 minutes. The request named an architecture, so it becomes one candidate.

**What the answer rests on.** The pipeline builds for 6 minutes, tests for 38 and rolls out for 6. Those are observations. “Tests run on one machine” is a habit. “Every test must pass before release” is a stated limit.

**What follows.** Suppose building and rolling out cost nothing. 38 minutes remain, so every answer that leaves the tests alone misses the target. With the other steps unchanged, tests must finish within 8 minutes. Nineteen independent tests of 2 minutes fit on five machines in 8 minutes. The total becomes 20.

**Compare.** Splitting the system also shortens the path if each service runs only its own tests. It adds network calls, separate releases and shared test environments. Choose it when teams need to release independently. Slow tests alone do not require it.

**What would reverse this?** Keep 38 minutes of tests, but let one test take 10 minutes by itself. More machines cannot finish before that test does. The total is at least 22 minutes, so the test has to be split, moved or removed. Check the longest single test before buying machines.

Run `python3 demo.py` for the bounds and `python3 experiment.py` for the reversal.
