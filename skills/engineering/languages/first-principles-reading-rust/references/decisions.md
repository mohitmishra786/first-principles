# Separate Rust ownership, guard lifetime and thread safety

Start from types. Track the owner, the access permission and the resource released by destruction separately. An owned String usually holds a pointer, length and capacity for a growable UTF-8 buffer. Moving it transfers responsibility for the allocation. A variable need not occupy a particular stack slot. Empty strings may allocate nothing.

## Read a generic pipeline

For a Vec of String, iter yields shared references, iter_mut yields exclusive ones and consuming the owned Vec with into_iter yields owned items. A map closure can move a capture or keep a borrow alive even before the iterator is consumed. Check the receiver and Item type at each step. Pattern matching Some(s) by value can partially move a field. Match on a reference to inspect without taking it.

A generic T has only the operations its bounds provide. Copy permits implicit duplication. Clone is explicit and may share an allocation, as Rc does. Lifetime parameters express relationships between valid borrows. They cannot extend the storage behind a returned reference. For a Result, trace both branches of the question-mark operator. On the error path control returns early through the applicable conversion and live locals leave scope.

## Why a guard changes the answer

The [ledger](../examples/ledger.rs) shares ownership on one thread through Rc. RefCell moves the borrowing check to runtime. Keeping a Ref guard alive blocks an exclusive borrow even after the last read of the value. Its destructor releases the borrow. A plain shared reference has no analogous release destructor.

A destructor can also cause a compile-time conflict. In [holder.rs](../examples/holder.rs) a struct stores a shared borrow, and its last visible use comes before push_str, so the program compiles. Add `impl Drop for View<'_>` with an empty body and predict again. The implicit drop at scope exit now counts as a use, and push_str fails with E0502. Calling drop(view) before the push fixes it.

Run `d=$(mktemp -d) && rustc --edition=2021 ledger.rs -o "$d/ledger" && "$d/ledger"` from examples. Predict the error path if the second update moves before drop. A successful compilation cannot prove a dynamic borrow will succeed.

For threads, Send permits transfer and Sync permits shared access across threads. Arc manages shared ownership atomically. For shared mutation consider Arc with Mutex protecting a suitable value, or transfer ownership through a channel. Avoid holding a blocking guard across a suspension. A race-free program can still deadlock.

Read the first relevant diagnostic, its spans and expected types. E0382 suggests use after move. E0502 indicates incompatible borrowing. Preserve ownership intent before accepting a clone suggestion.

[The Rust Book, §15.5](https://doc.rust-lang.org/book/ch15-05-interior-mutability.html) covers runtime borrowing. [§16.4](https://doc.rust-lang.org/book/ch16-04-extensible-concurrency-sync-and-send.html) covers thread traits. The [Rust Reference, Destructors](https://doc.rust-lang.org/reference/destructors.html) specifies drop scopes. [The Rustonomicon, Lifetimes](https://doc.rust-lang.org/nomicon/lifetimes.html) shows a destructor extending a borrow. These are living references. The experiment uses edition 2021 and makes no claim about temporary lifetimes in other editions.
