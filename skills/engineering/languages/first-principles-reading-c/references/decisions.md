# Trace C object lifetimes, representation and safe resizing

Assume ordinary hosted C17 and a reader who knows assignment. When a machine trace and source disagree, first identify which operations have defined behavior.

## Name the object before interpreting bytes

Scope governs where an identifier can be used. Lifetime governs whether its object exists. A block static has local scope and static storage duration. An automatic local generally ends at block exit. Allocated storage survives the function that obtained it. Thread storage is per thread. A pointer can outlive its target without remaining usable.

An array expression usually converts to a pointer to its first element. Exceptions include sizeof applied to the array and unary address-of. Array parameters adjust to pointers. Count elements before passing the argument. Adding one advances by one element. Stay within that array or one past, never dereference the end. Subtract pointers only within that same array, including the end, with a representable difference.

An object representation consists of bytes. Inspect it through unsigned char. Padding, alignment requirements and byte order can matter. Measure sizeof, _Alignof and offsetof on the chosen target. A cast alone establishes neither suitable alignment nor permission to access through an incompatible type. Compare struct fields, and serialize an explicit format rather than native padding.

## Grow a packet buffer

The [example](../examples/buffer.c) has one owner. The count is positive and in elements. Check multiplication before allocation. A failed nonzero resize leaves the original allocation available. A successful resize ends the old object's lifetime even when storage is reused. Reacquire interior pointers from saved offsets and initialize new elements before reading. Avoid zero-size realloc for portable ownership logic.

Run `d=$(mktemp -d) && cc -std=c17 -Wall -Wextra -Wpedantic -Werror buffer.c -o "$d/b" && "$d/b"` from examples. The rejected count would wrap to one int if multiplied unchecked, so realloc could succeed with a buffer far too small. A request for SIZE_MAX elements would miss that bug, because its wrapped size is still huge and the allocator refuses it anyway. Predict what must change to shrink below the saved index.

## Identify the boundary of the evidence

Undefined behavior imposes no requirements. Unspecified behavior permits alternatives without a documentation obligation, such as the order of independent argument evaluations. Implementation-defined choices must be documented, such as signedness of plain char. A debugger observation is evidence for that build. The abstract machine does not promise stack slots.

Separate preprocessing and translation from linking. Compile with -c to check a translation unit, then link all required definitions. A missing symbol can survive the first command.

[WG14 N1570, C11 draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf), §§3.4, 5.1.1.2, 6.2.2, 6.2.4–6.2.6, 6.3.2.1, 6.5–6.5.6, 6.7.2.1, 6.7.6.3, 6.9, 7.19 and 7.22.3 support the rules used here. This is an earlier draft, not an ABI manual. The program targets C17 and avoids version-sensitive zero-size resizing.
