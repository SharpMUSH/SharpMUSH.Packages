On this game your skills come from three modes, rated Good (+3), Fair (+2) and Average (+1). Each mode holds a set of skills; a skill takes the rating of your best mode that holds it.

- `+mode` shows your modes, skill points and stress boxes; `+mode <name>` someone else's, when you may read their sheet.
- `+mode/list` lists the modes and their skills. Weird modes, such as Robot or Pilot, allow mega-stunts.
- `+mode/set <mode>=<rating>` chooses a mode: `+mode/set science=good`. Leave the rating out to drop it.
- `+mode/focus <skill>` spends skill points on a skill in one of your modes: 1 point focuses it (+1), 2 more specialize it (+2). `+mode/unfocus <skill>` takes a step back.
- `+mode/stress <mode>=physical`, `mental` or `split` says where a mode's extra stress boxes go, when its skills give both kinds.

A skill in two of your modes is focused for free, and in all three specialized. Fair and Good modes with Athletics or Physique add physical stress boxes, with Provoke or Will mental ones.

You choose modes until your character is approved; then staff change them, and `+mode/focus` still spends any skill points you have left. `+sheet/set` does not rate skills here. `+chargen` walks you through modes and skill points, and `+sheet/ledger` shows what each mode grants: a staff grant stays when your modes change.

After that, awards from staff change them: `+sheet/advance modes <mode>=<mode>` switches two modes' ratings for a milestone, and `+sheet/advance point` buys a skill point for a skill step, which `+mode/focus` spends. See [[+help sheet/advance|help:sheet-fate.sheet/advance]].

For example:

`+mode/set science=fair`

Output: `[SCIENCE] Done: Bob's Science mode is Fair (+2): Will, Chemistry, Engineering, Exobiology, Mechanics, Physics, Robotics, and Other sciences.`

See [[+help mode/mega|help:atomic-robo.mode/mega]] for mega-stunts.

**See also:** [[atomic-robo|help:atomic-robo.atomic-robo]] · [[machine|help:atomic-robo.machine]] · [[invent|help:atomic-robo.invent]] · [[brainstorm|help:atomic-robo.brainstorm]]
