# From operations to a structure

Begin with what the program asks most often, then check what that choice costs elsewhere.

| Frequent question | Candidate | What it gives up |
| --- | --- | --- |
| Is this key present? | Hash table | Order, and speed if many keys collide |
| What is next above this key? | Balanced tree or sorted array | A tree uses more memory, an array makes insertion slow |
| What is the smallest now? | Heap | Finding or removing an arbitrary item |
| What came first or last? | Queue or stack | Access to the middle |
| Are these two connected? | Union-find | Undoing a connection |
| About how many distinct items? | Probabilistic sketch | An exact answer |

If the data is small or already sorted, a plain scan can win and is easier to get right. The table shows costs as they grow. The [optimization lesson](https://github.com/mohitmishra786/first-principles/blob/main/skills/engineering/diagnostics/first-principles-optimization/SKILL.md) covers measuring a finished version.

## Checking an invariant

Say it in one sentence about the state between steps. For the [sliding window](../examples/demo.py) it reads “the positions kept are in order, their values never increase, and each value dropped is matched or beaten by a later one”. Then ask three questions. Is it true before the first step? If it is true now and one step runs, is it still true? When the loop ends, does it give the answer? A gap in the second question is usually the bug.

For a search that halves a range, state which side can still contain the answer, including at the ends. Then confirm that the range gets smaller on every path. A midpoint rounded the wrong way can leave a range of two unchanged forever.

## Average, amortized and worst

An average depends on which inputs arrive. An amortized bound covers any sequence but allows single slow steps. A worst case covers each step. Public services should assume someone will send the bad input. A deadline applies to the slow step, so an amortized bound may not satisfy it.

## When a claim beats the floor

Sorting by comparisons needs at least enough comparisons to tell every ordering apart. Counting sort goes below that because it uses the key's value as an index and needs a limited range. Look for the extra assumption, then ask whether your data keeps it.

Boyer and Moore describe [the majority vote algorithm](https://www.cs.utexas.edu/~moore/best-ideas/mjrty/) as finding the majority element “provided there is such an element”. The [experiment](../examples/experiment.py) shows what happens without one.
