The GM of an encounter, and sheet keepers, put obstacles in and run them:

- `+obstacle/list` lists the library; `+obstacle/list <name>` shows one.
- `+obstacle/add <obstacle>[/<PCs' best skill>][=<name>]` puts one from the library in, its rating moved to match the PCs. One with a countdown starts it.
- `+obstacle/hazard <name>=<rating>[/<weapon>]` and `+obstacle/block <name>=<rating>[/<weapon>]` make one: `+obstacle/hazard Flame Jets=great/2`.
- `+obstacle/distraction <name>=<choice>[/<opposition>]` makes a distraction; `+obstacle/repercussion <obstacle>=<what happens>` adds what leaving it costs.
- `+obstacle/roll <hazard>[+<n>][=<opposition>]` takes a hazard's turn. Against an opposition it says how hard it hits.
- `+obstacle/remove <obstacle>` takes one out.

A hazard's rating is usually at least the PCs' best skill; a block's no more than one above it.

For example:

`+obstacle/roll sniper+1=fair`

Output: `[OBSTACLE] Distant Sniper acts: Distant Sniper: 4dF[0, -1, 0, 1] + 6 = 6 (Fantastic) against Fair (+2): success with style, 4 shifts (roll 2) As an attack it hits for 8 shifts, with its Weapon:4.`
