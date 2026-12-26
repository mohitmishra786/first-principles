class Writer:
    def __init__(self, fail):
        self.fail = fail
        self.closed = 0

    def write(self):
        if self.fail:
            raise OSError("write failed")

    def close(self):
        self.closed += 1


def original(w):
    try:
        w.write()
    finally:
        w.close()


def proposed(w):
    w.write()
    w.close()


for operation in (original, proposed):
    for fail in (True, False):
        handle = Writer(fail)
        try:
            operation(handle)
        except OSError as exc:
            assert fail and str(exc) == "write failed"
        else:
            assert not fail
        assert handle.closed == int(not fail or operation is original)
        print(operation.__name__, fail, handle.closed)
