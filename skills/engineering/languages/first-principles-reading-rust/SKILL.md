---
name: first-principles-reading-rust
description: Predict Rust ownership, moves and borrow conflicts, including why a small edit changes what compiles. Skip formatting alone.
---

# Follow the value and its uses

Start with the changed expression, expected output, types and relevant edition.
Ask for the minimal excerpt or diagnostic only if it would change the analysis.

1. Mark the owner and each binding. Check whether the type implements Copy.
   A plain binding from an owned String moves it. Copying a shared reference
   leaves the same referent and can extend the borrow through another name.
2. For each access mark read, move, shared borrow or exclusive borrow.
   Include method receiver adjustments. Trace all later uses, including
   aliases, references returned by calls and a Drop implementation that
   runs at scope exit. In straight-line code compare
   the last required use with the competing access. Scope alone is insufficient.
3. Predict acceptance and exact output, or identify both conflicting spans
   and the relevant error. Choose the smallest edit preserving intent.
   Read earlier for the old value, borrow again afterward for the new one,
   and duplicate data only when independent ownership is needed.
4. Check the smallest pair under the stated edition. Distinguish compiler
   evidence from the underlying ownership rule. Never present runtime output
   for rejected code. Stop when the edit and its consequence are explained.

See the [trace](examples/trace.md), [accepted program](examples/before.rs)
and [intentional conflict](examples/after.rs).

When a borrow ends later than expected, look for guards, captures, generic bounds and suspension points. [Decision guide](references/decisions.md) · [Experiment](examples/ledger.rs) · [Borrow holder](examples/holder.rs).

Reply with what was asked, at the length it needs. Keep a doubt that could change the reader's decision. Leave out these steps, side notes and any claim you have not checked.
