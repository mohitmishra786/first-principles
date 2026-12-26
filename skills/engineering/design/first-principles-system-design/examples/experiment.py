def excess(load, limit):
    return [max(0, rate - limit) for rate in load]


original = [140, 30, 30]
coarse = [70, 100, 30]
fine = [70, 65, 65]
assert sum(original) == sum(coarse) == sum(fine) == 200
assert sum(excess(original, 100)) * 60 == 2400
assert excess(coarse, 80) == [0, 20, 0]
assert excess(fine, 80) == [0, 0, 0]
assert len(fine[:-1]) * 80 < sum(fine)
print("The finer split meets the reserve target until a shard is lost.")
