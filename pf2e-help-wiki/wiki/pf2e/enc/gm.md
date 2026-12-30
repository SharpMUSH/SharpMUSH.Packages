Running an encounter you started.

- `+enc/init` rolls initiative for everyone without it, and `+enc/next` starts the next turn. At the start of a turn a creature's regeneration or fast healing heals it, unless damage of a type that stops its regeneration hit it since its last turn, and a dying character makes a recovery check. At the end of a turn persistent damage is rolled with its DC 15 flat check (lower for a creature whose rules lower it, such as a charhide goblin against fire), and frightened goes down.
- `+enc/look <creature>` shows its statistics, Strikes and abilities, elite or weak and conditions counted. Only you see a creature's; characters use `+recall`.
- `+enc/strike <who>:<target>[=<Strike>]` Strikes for anyone, such as `+enc/strike 4:Amiri=Jaws`. A creature immune to critical hits takes a critical hit as a hit. A hit brings the Strike's attack effects: an affliction, such as a venom, is saved against at once; Grab, Knockdown and Push are named with their `+act` command.
- `+enc/damage <who>=<amount or formula>` and `+enc/heal <who>=<amount or formula>`. A typed formula such as `2d6 fire` meets weaknesses, resistances and immunities. `+enc/damage/half` halves the damage, rounded down, and `+enc/damage/double` doubles it, both before weaknesses and resistances.
- `+enc/cond <who>=<condition>[ <value>][/<rounds>]`, where a value of 0 takes it off, and `+enc/persist <who>=<formula> <type>`, where `0 <type>` ends it.
- `+enc/afflict <who>=<poison or disease>` exposes anyone to an affliction from the game's items, such as `+enc/afflict Amiri=arsenic`; `=-<name>` ends one. A failed save starts stage 1, a critical failure stage 2, after the onset. At the end of the afflicted one's turn, when the stage's time is up, they save again: two stages better on a critical success, one on a success, one worse on a failure, two on a critical failure. Each stage brings its damage and conditions; the maximum duration ends it.
- `+enc/effect <who>=<effect>` gives anyone an effect from Foundry's effects, such as `+enc/effect Amiri=Inspire Courage`; `=-<effect>` ends it. An effect with a choice takes `as <choice>`, and one on an item `on <item>`: `+enc/effect Amiri=Precious Metals as silver on greataxe`. Without `on`, it goes on the only item that fits. A roll's note that links an effect the encounter does not put on anyone ends with this command for it.
- `+enc/badge <who>=<effect> <value>` sets an effect's badge, the number Foundry shows on it, such as Bless's aura or the hydra's heads; `+1` and `-1` move it. A counter starts at its own value and a formula, such as Devise a Stratagem's d20, is rolled when the effect starts. A counter taken below its least ends the effect. Effects end on their own when their rounds are over.
- `+enc/keep [<who>]` writes characters' Hit Points, wounded, the day's spells, Focus Points and items made, and the consumables used, and the damage their shields took, back to their sheets. Without it, a fight leaves sheets as they were.
- `+enc/undo` and `+enc/redo` step through the last 20 changes.
- `+enc/award [<XP>] [<reason>]` writes the encounter's XP into each character's XP ledger, once: what the creatures and hazards are worth scaled to four characters, as GM Core does for other party sizes, or the amount given.
- `+enc/end` ends the encounter, and tells you when no XP was given.

Example:

`+enc/award`

Output: `[PF2E] Done: God gives each character in the encounter 72 XP, written in their XP ledgers.`

**See also:** [[pf2e/enc/build|help:pf2e.pf2e/enc/build]] · [[pf2e/advance|help:pf2e.pf2e/advance]] · [[pf2e/enc|help:pf2e.pf2e/enc]]
