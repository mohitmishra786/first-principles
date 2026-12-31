# Which step should a data move start with?

A small team plans to move customer records to a new service. Durations are invented, in days.

| Step | Days | Needs |
| --- | --- | --- |
| Export sample | 1 | |
| Check that old dates load | 1 | Export sample |
| Build import | 8 | Check that old dates load |
| Write help pages | 4 | |
| Switch over | 1 | Build import, Write help pages |

The longest chain is export, check, build, switch, which takes 11 days. Finishing the help pages sooner does not shorten it, so a second writer changes nothing. Splitting the import could.

The first draft put the date check after the import. The finish date was the same, 11 days. The loss was different. If old dates fail to load, the first draft finds out on day ten, with eight days of import work at risk. This order finds out on day two. The shared finish date hides that, so compare plans by what a failure costs too.

**Change one fact.** Help pages now take 12 days. They become the longest chain and the finish moves to 13. Work on the import no longer sets the date.

Switching over is hard to undo. Before it, the plan needs a restored copy that someone has opened and a person who says yes.

Run `python3 demo.py` for both finish dates.
