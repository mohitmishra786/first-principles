import os
import threading

from demo import read_exact


def send(*parts, close=True):
    reader, writer = os.pipe()
    for part in parts:
        os.write(writer, part)
    if close:
        os.close(writer)
    return reader, writer


reader, _ = send(b"hello ", b"world")
assert read_exact(reader, 11) == b"hello world"
assert read_exact(reader, 0) == b""
os.close(reader)
# It takes only what was asked for, so the next message stays intact.
reader, _ = send(b"onetwo")
assert read_exact(reader, 3) == b"one" and read_exact(reader, 3) == b"two"
os.close(reader)
reader, _ = send(b"hel")
try:
    read_exact(reader, 11)
except EOFError:
    pass
else:
    raise AssertionError("accepted half a message")
os.close(reader)
# A message larger than one delivery arrives whole from a slower writer.
reader, writer = os.pipe()
body = bytes(range(256)) * 2000


def feed():
    view = memoryview(body)
    while view:
        view = view[os.write(writer, view[:777]):]
    os.close(writer)


thread = threading.Thread(target=feed, daemon=True)
thread.start()
assert read_exact(reader, len(body)) == body
thread.join()
os.close(reader)
