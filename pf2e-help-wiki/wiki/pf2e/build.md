`+build` makes your character. Type it on its own to see every step, what is done and what to type next.

## Steps

- `+build/ancestry <name>`, `+build/heritage <name>`, `+build/background <name>`, `+build/class <name>`. The start of a name is enough when only one fits: `+build/heritage ancient`. What each brings comes with it.
- `+build/boost ancestry=<attributes>`, `+build/boost background=<attributes>`, `+build/boost class=<attribute>`, `+build/boost 1=<four attributes>`, and four more at levels 5, 10, 15 and 20: `+build/boost 5=<four attributes>`. With gradual boosts ([[+help pf2e/variants|help:pf2e.pf2e/variants]]) a level from 2 to 5, 7 to 10, 12 to 15 or 17 to 20 gives one: `+build/boost 3=<attribute>`. Type a set on its own, such as `+build/boost background`, to see what it asks for.
- `+build/skills <skill> <skill> ...`: every skill your class lets you choose, in one line. The skills you are already trained in show on `+build/list skills`.
- `+build/language <name> ...`: your extra languages, in one line.
- `+build/feat <slot>=<name>`: a feat for a slot, such as `+build/feat class-1=Sudden Charge`. `+build/list feats class-1` lists only the feats whose prerequisites you meet. With Free Archetype ([[+help pf2e/variants|help:pf2e.pf2e/variants]]) every even level has an `archetype-<level>` slot as well.
- `+build/choose <number or name>=<option>`: a choice a feature asks for, such as `+build/choose instinct=giant` or `+build/choose deity=Solenne` ([[+help pf2e/deity|help:pf2e.pf2e/deity]]). `+build/list choice instinct` lists the options.
- `+build/spell <name>`, `+build/unspell <name>`: the spells a spontaneous caster, a wizard or a witch knows, and focus spells. `+build/list spells 1` lists the rank 1 spells of your tradition, `+build/list spells cantrips` the cantrips, `+build/list spells 1 any` every tradition's. A spontaneous caster learns as many spells of a rank as they have slots, a wizard's spellbook and a witch's familiar hold 10 cantrips and 5 spells plus 2 a level. A cleric or druid learns none: they prepare any common spell of their tradition.
- `+build/signature <spell>[ at <rank>]`: a signature spell, with the Signature Spells feature.
- `+build/innate <spell>[=<times a day>]`: a spell you cast innately, from a feat such as Otherworldly Magic: a cantrip at will, another spell once a day unless you give a count (0 for at will). It uses Charisma and at least trained proficiency. `+build/uninnate <spell>` takes it off. The Blessed background brings Guidance at will; when the GM gives another blessing instead, take Guidance off with `+build/uninnate Guidance` (staff, once the sheet is finished) and add that one.
- `+build/formula <item>`, `+build/unformula <item>`: formulas for alchemical items of your level or lower, four from Alchemical Crafting and two a level from an alchemist's formula book.

## Gear

You start with 15 gp. `+build/list gear <text>` finds items, `+build/buy <item>[=<count>]`, `+build/sell <item>[=<count>]`, `+build/equip <item>=<held, worn or carried>`. Armor you buy is worn and a shield held when you have none; the rest is carried. Once the sheet is finished, selling gives half the price.

## Along the way

`+build/info <name>` describes anything. `+build/undo <step>` takes a step back, with everything that came with it. `+build/done` finishes the sheet; after that only staff change a choice already made, and each new level adds its own steps.

Example:

`+build/class Fighter`

Output: `[PF2E] Done: Class: Fighter.`

**See also:** [[pf2e/sheet|help:pf2e.pf2e/sheet]] · [[pf2e/advance|help:pf2e.pf2e/advance]]
