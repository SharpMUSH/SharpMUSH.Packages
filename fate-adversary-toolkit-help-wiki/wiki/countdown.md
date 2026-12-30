A countdown is a row of boxes: each trigger marks one, and when the last is marked its outcome happens. A countdown started in an encounter you run belongs to it and ends with it; one started anywhere else lasts until it is stopped.

- `+countdown` lists the countdowns you can see here; `+countdown <name>` shows one with its triggers.
- `+countdown/start <name>=<boxes>[/<outcome>]` starts one, 1 to 20 boxes. `+countdown/start <adversary or obstacle>` starts the one from the library.
- `+countdown/trigger <name>=<trigger>` notes what marks a box; `+countdown/outcome <name>=<outcome>` changes what happens at the end.
- `+countdown/tick <name>[=<why>]` marks a box for the room to see; `+countdown/untick <name>` takes one back.
- `+countdown/hide <name>` keeps it to you and sheet keepers, ticks too; again shows it.
- `+countdown/stop <name>` ends it.

Whoever started a countdown and sheet keepers change it.

For example:

`+countdown/tick bomb=An exchange elapses`

Output: `[COUNTDOWN] Ticking Time Bomb moves on (An exchange elapses): [X] [ ] [ ] [ ]`

**See also:** [[adversary|help:fate-adversary-toolkit.adversary]] · [[obstacle|help:fate-adversary-toolkit.obstacle]]
