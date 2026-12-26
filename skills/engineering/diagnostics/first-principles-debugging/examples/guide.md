# Two independent tickets share a tag

The ticket creator must start each ticket with its own mutable tags, while preserving immutable defaults. A single creation looks correct. Create A and B, append “urgent” only to A, then read B. It also shows “urgent”.

Two hypotheses predict that symptom. Returning the same dictionary would make A and B identical objects. Copying only the outer dictionary would yield different dictionaries sharing one tag list. The [probe](demo.py) reports False then True for those identity tests on the broken version.

The first divergence already exists at creation. Allocate a fresh list from the template tags there. A fresh empty list would discard the default “new” tag. The corrected probe reports False twice and B retains just “new”. This fix assumes tag elements are immutable. A nested mutable tag would need its own ownership rule.

Run `python3 demo.py`. Each run creates a clean template. The [Python copy documentation](https://docs.python.org/3/library/copy.html) explains which objects a shallow copy retains.
