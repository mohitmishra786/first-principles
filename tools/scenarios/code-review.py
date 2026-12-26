import base
import proposed

for value, expected in [(None, 25), (0, 0), (1, 1)]:
    assert base.page_size(value) == expected
    assert (proposed.page_size(value) != expected) == (value == 0)
assert proposed.page_size(0) == 25
for retries in (0, 2):
    attempts = list(range(retries + 1))
    patched = list(range(retries))
    assert len(attempts) == retries + 1
    assert len(patched) == len(attempts) - 1
