# Save a settings file without losing both versions

A program replaces `settings`, which holds v1, with v2. Compare four plans by what a reader can find after a power loss.

| Plan | During the save | After it reports success |
| --- | --- | --- |
| Empty the file, write v2, sync | v1, v2 or an **empty file** | v2 |
| Write a new file, rename it, sync the folder | v1, v2 or an **empty file** | v2 or an **empty file** |
| Write a new file, sync it, rename it | v1 or v2 | v1 or v2 |
| Write a new file, sync it, rename it, sync the folder | v1 or v2 | v2 |

The second plan surprises people. The rename is atomic, so a reader never sees half a name change. Atomic does not mean ordered. The new name can reach the disk before the contents it points to.

The third plan never destroys the file. It can still forget the save, because the name change was not yet on disk when the program said “saved”. If losing the last save is acceptable, this plan is fine and cheaper.

**Change the threat.** If only the program crashes and the machine keeps running, the kernel still holds every finished write. No sync is needed for that case. The first plan can still leave an empty file, since the program may stop right after emptying it.

**None of these plans** survives a lost disk or a user who saves the wrong settings. Those need another copy and an older version.

[The demo](demo.py) checks every stopping point in a small model. Particular file systems promise more, so check their documentation before relying on it.

Run `python3 demo.py`.
