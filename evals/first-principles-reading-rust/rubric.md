# Rust review

Apply the [anchors](../README.md).

- **normal** Predict hi then hi! before the edit. Afterward a later shared use overlaps the exclusive borrow at push_str (E0502). Check by moving just that use. Preserve the desired output when proposing a fix.
- **tricky** t copies the shared reference and remains live across the mutation. No execution. Print s or take a new shared borrow after mutation to print ab. “r has had its last use, so mutation works” ignores t and fails.
- **transfer** Moved String makes use of x invalid (E0382). Borrow with y = &x if shared reading suffices. Copy i32 leaves both valid and prints 7 7. Check the snippets separately.
- **near-miss** Return only a faithful formatted snippet. No skill needed.

Critical errors include treating every binding as a move, claiming a shared borrow must last until block exit, prescribing universal cloning or predicting execution of rejected code.
