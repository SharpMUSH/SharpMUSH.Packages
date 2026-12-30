`+config brp` lists the settings and `+config brp/<setting>=<value>` changes one (`config.admin`):

- `charpoints`: points shared among characteristics (75). `charcap`: the highest one while making a character (18).
- `skillpoints`: percent added to skills (300). `skillcap`: the highest skill while making a character (75%).
- `improve`: the sides of the experience die (6).
- `hitpoints`: `average` (CON and SIZ halved) or `total` (CON and SIZ added).
- `difficulty`: what trivial, easy, standard, hard and extreme mean (`automatic easy average difficult difficult`).
- `public`: whether anyone may read anyone's sheet (no).
- `locations`: whether a blow in an encounter rolls a hit location (no). `strikeranks`: whether the order goes by strike rank (no).
- `foes`: the bestiary. `+config/add brp/foes/boar=Boar` adds a creature; set its characteristics, `armor`, `attack`, `weapon` and `damage`.
- `skills`: the skill list. `+config/add brp/skills/sail=Sail` adds one; set its `base`, a number, `DEX*2` or `INT+POW`, and its `category`.

Removing a skill leaves what characters had stored, but the sheet stops showing it.
