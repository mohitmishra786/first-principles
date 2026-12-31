"""Recover a log whose last record may be cut short or damaged."""
import struct
import zlib

HEADER = struct.Struct(">II")


def pack(text):
    body = text.encode()
    return HEADER.pack(len(body), zlib.crc32(body)) + body


def replay(log):
    """Return whole records up to the first one that is incomplete or damaged."""
    out, at = [], 0
    while at + HEADER.size <= len(log):
        size, checksum = HEADER.unpack_from(log, at)
        body = log[at + HEADER.size:at + HEADER.size + size]
        if len(body) < size or zlib.crc32(body) != checksum:
            break
        out.append(body.decode())
        at += HEADER.size + size
    return out


def replay_lines(log):
    return [line.decode() for line in log.split(b"\n") if line]


records = ["pay 100", "pay 250"]
log, lines = b"".join(map(pack, records)), b"pay 100\npay 250\n"
assert replay(log) == replay_lines(lines) == records
# Cut the log at every byte. A real prefix always remains.
for cut in range(len(log)):
    assert replay(log[:cut]) == (records[:1] if cut >= len(pack(records[0])) else [])
# The plain format turns a cut record into a smaller payment that looks valid.
assert replay_lines(lines[:-2]) == ["pay 100", "pay 25"]
# A block in the middle may be missing even though later bytes arrived.
damaged = log[:-2] + b"\0" + log[-1:]
assert len(damaged) == len(log) and replay(damaged) == records[:1]


def totals(entries, start=0):
    total = start
    for entry in entries:
        kind, amount = entry.split()
        total = total + int(amount) if kind == "add" else int(amount)
    return total


# A crash during recovery means replaying again, over a partly recovered state.
assert totals(["add 5"], totals(["add 5"])) == 10
assert totals(["set 5"], totals(["set 5"])) == 5
print("Check each record, stop at the first bad one, and make replay repeatable.")
