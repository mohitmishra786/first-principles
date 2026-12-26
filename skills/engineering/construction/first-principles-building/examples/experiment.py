from queue import Queue
from threading import BoundedSemaphore

jobs = Queue()
slots = BoundedSemaphore(1)


def offer(job):
    if not slots.acquire(blocking=False):
        return False
    try:
        jobs.put_nowait(job)
    except BaseException:
        slots.release()
        raise
    return True


def work(operation):
    job = jobs.get_nowait()
    try:
        operation(job)
    finally:
        jobs.task_done()
        slots.release()


def interrupted(job):
    assert job == "a" and not offer("b")
    raise ValueError("bad job")


assert offer("a")
try:
    work(interrupted)
except ValueError as error:
    assert str(error) == "bad job"
assert offer("c")
seen = []
work(seen.append)
assert seen == ["c"]
print("Active slot retained and recovered after failure.")
