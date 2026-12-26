# Does each workshop need a room of its own?

Three workshops each need one room for two consecutive hours. All must finish within four hours. Each room hosts one workshop at a time. Assume free turnover, interchangeable rooms and no audience conflicts.

Six room-hours divided by four hours gives a lower bound of two rooms. Schedule A then B in room 1 and C in room 2 during A. The allocation meets the bound. Three rooms would only be necessary if the events had to overlap or another constraint prevented this pairing.

Shorten the window to three hours. The same lower bound now misleads. No room can host two consecutive two-hour sessions, so two rooms admit only two workshops. Three rooms work. This packing argument also covers fractional start times.

Run `python3 demo.py` here. The [enumerator](demo.py) assigns equal indivisible durations to rooms, then packs each room from time zero. That search suffices only because all windows and room capabilities coincide. Fixed start times would require a different check.
