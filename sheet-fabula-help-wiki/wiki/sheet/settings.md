`+config fabula` lists the settings and `+config fabula/<setting>=<value>` changes one (`config.admin`):

- `start`: the levels a new character shares among classes (5).
- `maxlevel`: the highest level (50).
- `spreads`: the starting attribute dice, sets of four separated by `|`.
- `dls`: the Difficulty Levels of trivial, easy, standard, hard and extreme (`5 7 10 13 16`).
- `window`: seconds after a check that invokes may change it (600).
- `public`: whether anyone may read anyone's sheet (no).
- `classes`: the class list, with what each class's first level gives. `+config/add fabula/classes/floralist=Floralist` adds one.
- `surrender`: the Fabula Points a character gains for surrendering (2).
- `foes`: the bestiary. `+config/add fabula/foes/<key>=<name>` adds a foe.
