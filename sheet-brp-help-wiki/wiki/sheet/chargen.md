Making a character takes two steps. `+sheet/chargen` shows each and what comes next.

1. `+sheet/set <characteristic>=<value>` shares out 75 points among the seven characteristics, each from 3 to 18, unless your game changed those numbers. `+sheet/set dex=` takes its points back.
2. `+sheet/set <skill>=<percent>` raises a skill above its base chance, from 300 skill points, at most 75% in one skill. `+sheet/set <skill>=` puts it back to its base.

Base chances follow your characteristics, so set those first.

For example:

`+sheet/set climb=55`

Output: `[SHEET] Done: Climb is 55% on Alice's sheet. Next: +sheet/set <skill>=<percent>. 285 of 300 skill points left.`

When every skill point is spent, your sheet is complete. Once you are approved, staff change it.
