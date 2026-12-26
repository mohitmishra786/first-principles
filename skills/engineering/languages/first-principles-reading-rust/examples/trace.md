# Does a later print need the old borrow?

In [before.rs](before.rs) the binding text owns a String. Creating view
borrows that String for reading. Printing through view reads “tea”. This is
the last use requiring that borrow. The call to push_str borrows text
exclusively for the call via its &mut self receiver. The final print borrows
text afresh and reads “tea!”. Ownership stays with text.

Move the view print below the push in [after.rs](after.rs). The later read
requires the shared borrow to span the call. That conflicts with exclusive
access even if the string has spare capacity. Compilation fails with E0502.
No line runs. To read the updated value, create view after the push instead.

From this directory, run the commands separately with Rust 2021.

```sh
out=$(mktemp -d)
rustc --edition=2021 before.rs -o "$out/before" && "$out/before"
rustc --edition=2021 after.rs -o "$out/after"
```

Verify the [receiver type](https://doc.rust-lang.org/std/string/struct.String.html#method.push_str)
and the [borrowing rules](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html).
