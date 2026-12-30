The GM brings foes in and runs them. Each foe is a copy of a bestiary entry, so what happens to it stays in this encounter.

- `+foe` lists the bestiary, and `+foe <foe>` shows one with its numbers worked out; in an encounter you run, with that foe's HP, MP, defences and status effects.
- `+encounter/foe [<count>] <foe>` brings foes in. Several of one foe are A, B, C.
- `+encounter/begin` starts round 1 with the side `+encounter/initiative` chose, or the characters. `+encounter/begin characters` or `foes` names the side.
- `+foe/attack <foe>=<target>[/<attack>]` rolls one of its attacks, the first unless you name or number one, and deals the damage on a hit.
- `+foe/hp <foe>=-<n>`, `/mp` and `/status <foe>=<effect>` change a foe's copy; `/status` with an effect it has takes it off, `=clear` all of them. `+foe/remove <foe>` takes it out.
- `+encounter/damage <who>=<n> [<type>]` deals damage by hand, after affinities.
- `+encounter/turn <who>` and `/guard <who>` act for anyone, `+encounter/undo <who>` gives a turn back and `+encounter/round` starts the next round.
- `+foe/picture` and `+foe/art` set what the battle screen draws for a foe: see [[+help encounter/screen|help:sheet-fabula.encounter/screen]].

For example:

`+encounter/foe 2 bramble-imp`

Output: `[SHEET] Eli brings Bramble Imp A and Bramble Imp B into Hedge fight (#10).`

`+foe/attack hound=finn`

Output: `[SHEET] Rust Hound uses Bite on Finn's Defense: Dexterity + Might: d10[10] + d8[7] + 1 = 18 vs 8: a success, high roll 10 (roll 2582). Finn takes 15 physical damage (HP 25 of 40). Round 1: the characters' turn. Finn has a turn left.`
