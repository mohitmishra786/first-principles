# Cut a twelve-minute talk to six

A team wants a director to delay a release by one week. The talk and its times are invented.

| Slide headline | Minutes | Rests on |
| --- | --- | --- |
| We should release one week later | 1 | The bug corrupts saved drafts, The fix needs a week of testing |
| The bug corrupts saved drafts | 2 | |
| The fix needs a week of testing | 2 | A one-day test missed this bug |
| A one-day test missed this bug | 1 | |
| Our team grew this year | 3 | |
| The new design is popular | 3 | |

The original headlines were “Background”, “Status”, “Testing” and “Next steps”. Read alone, they said nothing. These headlines state the case even to someone who arrives late.

The meeting is running over and six minutes remain. Follow the request back through what it rests on. Four slides carry it, and they take six minutes. Team growth and the popular design support nothing, so they go.

**Now five minutes remain.** No whole slide can go without leaving a claim unsupported. Shorten the evidence inside a slide, or send the detail beforehand. Dropping “a one-day test missed this bug” looks easy, but then the director has no reason to believe the week is needed.

**Where does the request go?** A director who must decide should hear it first and the reasons after it. When teaching the same bug to new engineers, show the corrupted draft first and let them ask why.

Run `python3 demo.py` for both cuts.
