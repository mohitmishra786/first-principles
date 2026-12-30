"""One period and site. Lineage and revision links are supplied by the reader."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    label: str
    unit: str
    count: int
    origin: str
    replaces: str = ""


def evidence(records, unit):
    rows = [r for r in records if r.unit == unit]
    superseded = {r.replaces for r in records if r.replaces}
    result = {}
    for row in rows:
        if row.origin not in superseded:
            result.setdefault(row.count, set()).add(row.origin)
    return result


archive = [Record("A", "entries", 120, "A"), Record("B", "entries", 120, "A"),
           Record("C", "entries", 118, "C", "A"), Record("D", "members", 90, "D")]

if __name__ == "__main__":
    for target in ("entries", "members", "visitors"):
        print(target, evidence(archive, target))
