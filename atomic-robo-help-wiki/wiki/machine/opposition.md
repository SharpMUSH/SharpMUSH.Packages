Giant robots and monsters for the GM to fight are NPCs made with `+npc`, with a scale, a Weapon and an Armor of their own:

- `+npc/set <npc>/scale=<scale>` sets its scale. Without one it is the smallest, a person.
- `+npc/set <npc>/weapon=<0 to 4>` adds to the harm its hits do. `+npc/set <npc>/armor=<0 to 4>` takes that many shifts off each hit it takes.
- `+encounter/roll <npc>/<skill>=<opposition> vs <scale>` rolls for it against something of that scale, with the steps between them counted as for a machine. Leave out `vs` for a foe of its own size.
- `+encounter/harm <npc>=<shifts>` takes its Armor off first.

A pilot attacks it with `+machine/check <skill>=<opposition> vs <its scale>`.

For example:

`+encounter/roll kaiju/fight=fair vs person`

Output: `[SHEET] Kaiju Mk II rolls Fight: 4dF[-1, 0, 0, 0] + 6 = 5 (Superb) against Fair (+2): success with style, 3 shifts (roll 35) Titan against person: +3 to the roll. As an attack it hits for 6 shifts (3 + Weapon:3).`
