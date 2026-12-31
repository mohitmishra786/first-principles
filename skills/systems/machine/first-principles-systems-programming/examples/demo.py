"""Read a whole message from a real pipe, which may deliver it in pieces."""
import os


def read_exact(handle, count):
    """Return exactly count bytes, or raise if the stream ends first."""
    parts, left = [], count
    while left:
        part = os.read(handle, left)
        if not part:
            raise EOFError(f"stream ended with {left} of {count} bytes missing")
        parts.append(part)
        left -= len(part)
    return b"".join(parts)


if __name__ == "__main__":
    reader, writer = os.pipe()
    os.write(writer, b"hello ")
    print("one read, up to 100 bytes:", os.read(reader, 100))
    os.write(writer, b"hello ")
    os.write(writer, b"world")
    print("read until complete:", read_exact(reader, 11))
    os.write(writer, b"hel")
    os.close(writer)
    try:
        read_exact(reader, 11)
    except EOFError as error:
        print("closed early:", error)
    os.close(reader)
