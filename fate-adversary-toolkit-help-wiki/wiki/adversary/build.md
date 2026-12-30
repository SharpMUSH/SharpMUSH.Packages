`+adversary/build <name>=<type> <skill> <skill>...[/<PCs' best skill>]` builds an NPC on the Adversary Toolkit's recipe for its type. Name its skills best first.

- **threat**: its best skill one above the PCs' best, two a step lower, three two steps lower; long stress tracks and a mild consequence, and a stunt that helps it last.
- **hitter**: the same skills, short stress tracks and no consequences, and Weapon:2 with its best skill.
- **boss**: its best skill two above the PCs', then two, three, four skills a step lower each, down to Fair; every other skill Average (+1); mild and moderate consequences.
- **filler** `average`, `fair` or `good`: one skill at Average, Fair or Good (a good filler also has a second at Average), one stress box per step, no consequences.
- `tough` after threat, hitter or boss (`threat tough fight will`) adds one to every skill and a consequence.

Physique and Will lengthen a threat's or boss's stress tracks, as they do a PC's. On a game of approaches the skills you name are read as approaches (`+help adversary/settings`).

For example:

`+adversary/build Bruiser=threat physique fight athletics`

Output: `[ADVERSARY] Done: You build Bruiser, a threat against PCs whose best skill is Great (+4): Physique Superb (+5), Fight Great (+4), and Athletics Great (+4); stress physical [ ] [ ] [ ] [ ] [ ] and mental [ ] [ ] [ ]; consequences mild (2). +npc/aspect and +npc/stunt finish it, and +npc Bruiser shows it.`
