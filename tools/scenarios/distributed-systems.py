from demo import Payments, attempt, pay


def charged(key, *losses):
    service = Payments()
    pay(service, 30, key, losses)
    return service.charged


# The caller sees the same silence for two different states.
quiet, done = Payments(), Payments()
assert attempt(quiet, 30, None, "request") is attempt(done, 30, None, "reply") is None
assert (quiet.charged, done.charged) == (0, 30)
assert charged(None, "request", None) == 30 and charged(None, "reply", None) == 60
for losses in (("request", None), ("reply", None), ("reply", "reply", "request", None)):
    assert charged("order 7", *losses) == 30
# Nobody retries after a lost request, so nothing is charged.
assert charged("order 7", "request") == 0
# A new identifier per attempt defeats the repair. One per intention allows two purchases.
service = Payments()
attempt(service, 30, "try 1", "reply")
attempt(service, 30, "try 2", None)
assert service.charged == 60
service = Payments()
assert pay(service, 30, "order 7", [None]) == pay(service, 30, "order 7", [None])
pay(service, 30, "order 8", [None])
assert service.charged == 60
