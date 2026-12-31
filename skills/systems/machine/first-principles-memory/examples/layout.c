#include <stddef.h>
#include <stdio.h>

/* The same three fields in two orders. Sizes depend on the target. */
struct mixed {
    char tag;
    double value;
    char flag;
};

struct ordered {
    double value;
    char tag;
    char flag;
};

_Static_assert(offsetof(struct mixed, value) % _Alignof(double) == 0,
               "a field starts at a multiple of its alignment");
_Static_assert(sizeof(struct mixed) % _Alignof(struct mixed) == 0,
               "array elements stay aligned");

int main(void)
{
    size_t fields = sizeof(char) + sizeof(double) + sizeof(char);

    printf("fields need %zu\n", fields);
    printf("mixed takes %zu, value at %zu\n", sizeof(struct mixed),
           offsetof(struct mixed, value));
    printf("ordered takes %zu, value at %zu\n", sizeof(struct ordered),
           offsetof(struct ordered, value));
    printf("%s\n", sizeof(struct ordered) < sizeof(struct mixed)
                       ? "order changes the size here"
                       : "order makes no difference here");
    return 0;
}
