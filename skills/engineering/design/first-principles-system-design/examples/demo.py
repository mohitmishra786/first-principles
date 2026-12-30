"""Integer quantities and rates. Ideal fluid lower bounds. None means the queue cannot reach zero and stay there."""
from fractions import Fraction


def recovery(backlog, arrivals, capacity):
    if min(backlog, arrivals, capacity) < 0:
        raise ValueError("negative quantity")
    if capacity < arrivals or (backlog and capacity == arrivals):
        return None
    if backlog == 0:
        return 0
    return Fraction(backlog, capacity - arrivals)


if __name__ == "__main__":
    for connections in (1, 2):
        rate = min(20, connections * 8)
        print(connections, recovery(50 * 6, 6, rate), "seconds")
