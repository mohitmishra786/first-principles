"""Records together or fields together? The access pattern decides."""
from demo import loads

RECORDS, FIELDS, BLOCK, SLOTS = 64, 4, 4, 8


def together(record, field):
    return record * FIELDS + field


def apart(record, field):
    return field * RECORDS + record


def cost(layout, reads):
    return loads([layout(r, f) for r, f in reads], BLOCK, SLOTS)


one_field = [(r, 0) for r in range(RECORDS)]
some_records = [(r, f) for r in range(0, RECORDS, 8) for f in range(FIELDS)]

# Summing one field of every record favors keeping that field together.
assert cost(together, one_field) == 64 and cost(apart, one_field) == 16
# Showing a few whole records favors keeping each record together.
assert cost(together, some_records) == 8 and cost(apart, some_records) == 32
# When each block holds one value there is nothing to gain from neighbors.
assert loads([together(*x) for x in one_field], 1, SLOTS) == \
       loads([apart(*x) for x in one_field], 1, SLOTS)
print("Neither layout is faster until you say what is read.")
