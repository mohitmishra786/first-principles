def broken(template):
    return template.copy()


def create(template):
    return {**template, "tags": list(template["tags"])}


def probe(factory):
    template = {"tags": ["new"], "priority": 1}
    a, b = factory(template), factory(template)
    identities = (a is b, a["tags"] is b["tags"])
    a["tags"].append("urgent")
    return identities, b, template


if __name__ == "__main__":
    for version in (broken, create):
        print(version.__name__, probe(version))
