"""Integer quantities and rates. Ideal fluid lower bounds. None means an existing backlog cannot drain."""
from fractions import Fraction


def recovery(backlog, arrivals, capacity):
    if min(backlog, arrivals, capacity) < 0:
        raise ValueError("negative quantity")
    if backlog == 0:
        return 0
    if capacity <= arrivals:
        return None
    return Fraction(backlog, capacity - arrivals)


if __name__ == "__main__":
    for connections in (1, 2):
        rate = min(20, connections * 8)
        print(connections, recovery(50 * 6, 6, rate), "seconds")
