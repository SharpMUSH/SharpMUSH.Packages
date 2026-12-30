`+machine` shows your machine: a giant robot, a tank, a starship. Machines are built at a scale, and scale counts when they meet something bigger or smaller.

- `+machine/set name=<name>` builds one; `/set scale=`, `concept=`, `flaw=`, `weapon=` and `armor=` fill it in: `+machine/set scale=titan`.
- `+machine/check <skill>=<opposition> vs <scale>` pilots it against something of that scale: `+machine/check combat=good vs person`. Leave out `vs` for a foe of its own size.
- `+machine/stress <box>` marks one of its stress boxes; `+machine/stress clear` empties them. In an encounter this marks the encounter's copy, as `+sheet/stress` does.
- `+machine/scrap` takes it off your sheet.

Each step of scale between the machine and its foe gives the larger one +1 on the roll, or 2 shifts of harm, or both, as the game sets. A hit adds the machine's Weapon rating; its Armor takes shifts off a hit it takes.

You fill the machine in until your character is approved. After that, `+sheet/advance machine concept=<aspect>` or `machine flaw=<aspect>` rewrites one for a milestone, and `+sheet/advance upgrade weapon` or `upgrade armor` raises one by 1, to 4 at most, for a skill step. `+sheet/clear` leaves the machine as it is, so what those bought stays spent.

For example:

`+machine/check vehicles=fair vs person`

Output: `[SCIENCE] Bob pilots Little Tin: Vehicles: 4dF[-1, 1, 1, 1] + 5 = 7 (Epic) against Fair (+2): success with style, 5 shifts (roll 25) Giant against person: +2 to the roll. As an attack it hits for 5 shifts.`

**See also:** [[mode|help:atomic-robo.mode]]
