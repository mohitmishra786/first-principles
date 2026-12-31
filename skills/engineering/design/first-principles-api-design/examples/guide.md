# Which of these changes breaks a caller?

A service sets a delivery slot. It accepts `morning` or `evening` and answers `booked` or `full`.

| Change | Old caller | Verdict |
| --- | --- | --- |
| Also accept `noon` | Never sends it | Safe |
| Stop accepting `evening` | Still sends it | Breaks |
| Never answer `full` | Has code that no longer runs | Safe |
| Also answer `waitlisted` | Has no branch for it | May break |

The rule points in opposite directions. For inputs, a new version may accept more. For results, it may return less. Adding something feels harmless in both, which is why the last row surprises people.

**“May break” depends on a promise.** If the first version said “treat any other answer as not booked”, a careful caller survives. Say that before anyone writes code against it. Afterwards you can only hope.

**A change with the same names can still break.** Suppose `booked` used to mean confirmed and now means requested. No checker that compares names will notice. The meaning is part of the interface.

**Look at the other direction.** During a rollout, a new caller may reach an old provider and send `noon`. Release the provider first, or let the caller handle a refusal.

Run `python3 demo.py` to test each row.
