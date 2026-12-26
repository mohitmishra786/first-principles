#include <assert.h>
#include <stdio.h>

static void swap(int *a, int *b)
{
    int saved = *a;
    *a = *b;
    *b = saved;
}

int main(void)
{
    int x = 2, y = 7;
    swap(&x, &y);
    assert(x == 7 && y == 2);
    printf("distinct %d %d\n", x, y);

    swap(&x, &x);
    assert(x == 7 && y == 2);
    printf("same %d %d\n", x, y);
}
