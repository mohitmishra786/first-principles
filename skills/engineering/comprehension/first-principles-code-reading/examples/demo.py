def alarm(readings, limit, log):
    def probe(value):
        log.append(value)
        return value >= limit

    for index, value in enumerate(readings):
        if value is not None and probe(value):
            return index
    return None


if __name__ == "__main__":
    for threshold in (5, 6):
        seen = []
        print(alarm([None, 0, 5, 9], threshold, seen), seen)
