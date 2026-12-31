"""Lose the request or the reply, then try again."""


class Payments:
    def __init__(self):
        self.charged = 0
        self.receipts = {}

    def charge(self, amount, key=None):
        if key is not None and key in self.receipts:
            return self.receipts[key]
        self.charged += amount
        receipt = f"receipt for {amount}"
        if key is not None:
            self.receipts[key] = receipt
        return receipt


def attempt(service, amount, key, lost):
    """Return what the caller sees. None means the wait ran out."""
    if lost == "request":
        return None
    reply = service.charge(amount, key)
    return None if lost == "reply" else reply


def pay(service, amount, key, losses):
    """Try once for each entry in losses until an answer arrives."""
    for lost in losses:
        reply = attempt(service, amount, key, lost)
        if reply is not None:
            return reply
    return None


if __name__ == "__main__":
    for key in (None, "order 7"):
        for lost in ("request", "reply"):
            service = Payments()
            pay(service, 30, key, [lost, None])
            print(f"{'with' if key else 'without'} identifier, lost {lost}:",
                  "charged", service.charged)
