"""Real pipes and files. Reads and writes are nonblocking, so nothing here can hang."""
import os
import tempfile


def poll(handle):
    """Bytes, b"" at the end of the stream, or None when a blocking read would wait."""
    try:
        return os.read(handle, 100)
    except BlockingIOError:
        return None


# A forgotten copy of the write end hides the end of the stream.
reader, writer = os.pipe()
os.set_blocking(reader, False)
inherited = os.dup(writer)
os.write(writer, b"done")
os.close(writer)
assert poll(reader) == b"done"
assert poll(reader) is None
os.close(inherited)
assert poll(reader) == b""
os.close(reader)

# A pipe has a limit. A blocking writer would stop here until someone reads.
reader, writer = os.pipe()
os.set_blocking(reader, False)
os.set_blocking(writer, False)
held = 0
try:
    while True:
        held += os.write(writer, b"x" * 1000)
except BlockingIOError:
    pass
assert held > 0
while poll(reader) is not None:
    pass
assert os.write(writer, b"x") == 1
os.close(writer)
os.close(reader)

# The name now leads to a new file. The open handle still refers to the old one.
with tempfile.TemporaryDirectory() as folder:
    path, other = os.path.join(folder, "plan"), os.path.join(folder, "next")
    for name, text in ((path, "checked"), (other, "swapped")):
        with open(name, "w") as file:
            file.write(text)
    handle = os.open(path, os.O_RDONLY)
    before = os.fstat(handle)
    os.replace(other, path)
    assert os.path.samestat(os.fstat(handle), before)
    assert not os.path.samestat(os.stat(path), before)
    assert os.read(handle, 100) == b"checked"
    os.close(handle)
print("Close every copy, drain before waiting, and question the handle.")
