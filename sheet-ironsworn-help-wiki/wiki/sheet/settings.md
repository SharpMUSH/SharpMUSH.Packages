`+config ironsworn` lists the settings and `+config ironsworn/<setting>=<value>` changes one (`config.admin`):

- `array`: the values a new character gives their stats (`3 2 2 1 1`).
- `starting`: how many assets a new character takes (3).
- `newasset`: the experience a new asset costs (3). `upgrade`: the experience each ability after the first costs (2).
- `adds`: what trivial, easy, standard, hard and extreme add to the action score (`2 1 0 -1 -2`).
- `public`: whether anyone may read anyone's sheet and vows (no).
- `stats`: the stat list. `+config/add ironsworn/stats/luck=Luck` adds one.
- `foes`: the bestiary. `+config/add ironsworn/foes/boar=Boar` adds a foe; set its `rank`, `nature`, `features`, `drives` and `tactics`.
- `assets`: the asset list, each with `type` (companion, path, talent or ritual), `health` for a companion, and `first`, `second` and `third` abilities. `+config/add ironsworn/assets/raven=Raven` adds one.

Removing a stat or an asset leaves what characters had stored, but the sheet stops showing it.
