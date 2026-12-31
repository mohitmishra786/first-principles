# Match the promise to the protection

| What can go wrong | What protects you | What does not |
| --- | --- | --- |
| The program crashes | Writes already handed to the kernel | Data still in the program's buffer |
| Power or the operating system fails | Sync of the contents and of the name | A write that merely returned |
| The disk or machine is lost | A second copy elsewhere, confirmed before you promise | A log on the same disk |
| Someone deletes or corrupts data | An older version that the mistake cannot reach | A replica, which copies the mistake |

Ask which rows the user cares about and how much recent work they can lose. That answer decides the cost.

## Syncs

Linux documents that syncing a file does [not necessarily sync the folder entry](https://man7.org/linux/man-pages/man2/fsync.2.html) that names it. Some file systems and mount options do more. Relying on that ties the program to them, so write it down if you choose to.

A failed sync is not a temporary problem to retry blindly. Rebello and others studied three Linux file systems and several applications in [Can Applications Recover from fsync Failures?](https://www.usenix.org/conference/atc20/presentation/rebello) and found that pages are marked clean after a failure. A second call can then succeed without the data. Reopen, and recover from the log or another copy.

## Cheaper promises

Each sync waits for a device. To reduce the cost, let several requests share one sync, or tell the user that the last moments may be lost. Turning syncs off changes the promise, so say so. Measure on the real device, since the cost varies widely.

## Logs

Write the intention, sync it, then change the main data. On restart, replay from the last known good point. The [experiment](../examples/experiment.py) checks each record's length and checksum. A checksum finds accidental damage and does not stop someone who can rewrite the log. Record final values, or give each record a number and skip those already applied, because recovery can itself be interrupted.

## Backups

Restore into an empty environment on a schedule, check the contents and time it. Keep a copy that a mistake or stolen account on the main system cannot delete.

SQLite describes a full protocol in [Atomic Commit in SQLite](https://www.sqlite.org/atomiccommit.html). Pillai and others, [All File Systems Are Not Created Equal](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai), show how applications come to depend on behavior that file systems do not share. For an ordinary application, use a database that already does this work.
