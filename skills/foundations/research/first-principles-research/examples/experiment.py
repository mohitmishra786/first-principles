def verdict(population, replies, yes):
    if not 0 <= yes <= replies <= population:
        raise ValueError("inconsistent counts")
    target = population // 2 + 1
    upper = yes + population - replies
    return "yes" if yes >= target else "no" if upper < target else "unknown"


assert verdict(120, 60, 50) == "unknown"
assert verdict(120, 71, 61) == "yes"
assert verdict(120, 120, 60) == "no"
assert verdict(120, 119, 60) == "unknown"
assert verdict(90, 0, 0) == "unknown"
print("A strict majority needs 61 verified votes.")
