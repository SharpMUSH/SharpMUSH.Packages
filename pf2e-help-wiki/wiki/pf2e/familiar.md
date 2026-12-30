`+familiar` shows your familiar, when a feat or class feature such as Familiar gives you one: its level, Hit Points, AC, saves, Perception, skills, Speeds, senses, resistances and today's abilities.

- Your familiar uses your level, your AC and saves, and your spellcasting attribute modifier plus your level for Perception, Acrobatics and Stealth; other skills use your level. It has 5 Hit Points a level.
- `+familiar/name <name>` names it.
- `+familiar/abilities <ability>[ as <choice>], ...` chooses its abilities for the day, two (four with Enhanced Familiar), once after each `+rest`. An ability with a choice takes it after `as`, two joined by `and`: `+familiar/abilities flier, resistance as fire and cold`. What an ability gives, such as a fly Speed, darkvision, resistance or more Hit Points, is on its statistics.
- Each name and day's abilities is an entry in the familiar's own ledger on your character.
- In an encounter the GM adds it with `+enc/add <your name>/familiar`. It is a minion on your side: it acts on your turn, two actions, and has no initiative of its own. You act for it as for yourself.

Example:

`+familiar`

Output:

```
Pip, Wren's familiar
Level:       3
HP:          15
AC:          17
Saves:       Fortitude +6, Reflex +7, Will +8
Perception:  +6
Skills:      Acrobatics and Stealth +6, others +3
Speed:       25 feet and fly 25 feet
Senses:      none
Resistances: fire 1 and cold 1
Abilities:   Flier and Resistance (fire and cold)
```

**See also:** [[pf2e/build|help:pf2e.pf2e/build]] · [[pf2e/enc|help:pf2e.pf2e/enc]]
