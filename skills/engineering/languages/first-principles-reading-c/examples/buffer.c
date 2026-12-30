#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int resize(int **owner, size_t count)
{
    if (!count || count > SIZE_MAX / sizeof **owner)
        return 0;
    int *next = realloc(*owner, count * sizeof **owner);
    if (!next)
        return 0;
    *owner = next;
    return 1;
}

int main(void)
{
    int *buf = NULL;
    if (!resize(&buf, 2))
        return 1;
    buf[0] = 3;
    buf[1] = 40;
    size_t saved = 1;
    /* Unchecked, this count wraps to a request for sizeof *buf bytes. */
    size_t wraps = SIZE_MAX / sizeof *buf + 2;
    if (resize(&buf, 0) || (sizeof *buf > 1 && resize(&buf, wraps))
            || !resize(&buf, 4)) {
        free(buf);
        return 1;
    }
    int *field = buf + saved;
    *field += 2;
    printf("%d %d\n", buf[0], *field);
    free(buf);
    return 0;
}
