# Does a swap need two objects?

**Short answer.** C passes pointer values by value. The stores through those
copies reach the caller's integers. With two valid pointers to the same
ordinary int and no restrict promise, this swap stores the original value
twice. Aliasing here is defined.

**Walkthrough.** In [swap.c](swap.c), x and y remain alive throughout both
calls. Each call gets fresh local objects a, b and saved. The symbol &x
means the address of x. The expression `*a` names the integer a points to.

| Operation | First call, a → x and b → y | Second call, a → x and b → x |
| --- | --- | --- |
| Entry | x = 2, y = 7 | x = 7, y = 2 |
| `saved = *a` | Read x, save 2 | Read x, save 7 |
| `*a = *b` | Read y, write 7 into x | Read x, write 7 into x |
| `*b = saved` | Read saved, write 2 into y | Read saved, write 7 into x |
| Return | x = 7, y = 2 | x = 7, y = 2 |

The locals cease to exist at return. The caller still has its integers.
Try the second call with &y twice. Which value gets written twice?

Run from this directory with assertions enabled.

```sh
out=$(mktemp -d)
cc -std=c17 -Wall -Wextra -Wpedantic -Werror swap.c -o "$out/swap" && "$out/swap"
```

See the [WG14 C11 draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)
§§6.2.4, 6.5.2.2, 6.5.3.2 and 6.5.16.1 for the lifetime, argument,
indirection and assignment rules also used here in C17.
