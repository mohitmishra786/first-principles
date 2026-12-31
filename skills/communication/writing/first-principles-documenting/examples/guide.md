# A page that notices when it is wrong

A help page says that a search returns ten results unless you ask for more. Someone raises the default to twenty-five and all code tests pass. The page is now wrong, and nobody hears about it until a reader is misled.

The sentence had no connection to the code. [The checked page](demo.py) contains a short session.

```text
>>> len(search(range(100)))
10
```

Python's `doctest` runs the session and compares the output. After the change it reports a mismatch, in the same place where the code changed.

**What the check misses.** The page also says “the default is ten” in ordinary words. That sentence is not run and stays wrong. Remove it, or leave the session as the only place that states the number.

**Try a clean start.** [The second experiment](experiment.py) follows three setup steps on the author's machine, where they work. On a new machine the second step fails, because the author created a folder months ago and never wrote it down. Repeating the steps on the same machine also fails until the first one tolerates an existing folder.

Run `python3 demo.py`, then `python3 experiment.py`. Before publishing a guide, follow it once in a disposable environment, using only what the page says.
