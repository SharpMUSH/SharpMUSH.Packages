`+config d20` lists the settings and `+config d20/<setting>=<value>` changes one (`config.admin`):

- `array`: the starting scores a new character gives their abilities (`15 14 13 12 10 8`). `trained`: how many skills they train (4).
- `score-default`, `score-min`, `score-max`: a score before it is set (10), the lowest (1), and the highest an advance takes it (20).
- `level-max`: the highest level (20). `advance`: the XP an advance costs (10).
- `hp-level`, `hp-ability`: hit points for each level (8), and the ability whose modifier adds to them (con).
- `bonus-base`, `bonus-every`: the training bonus at level 1 (2), and how many levels it takes to grow by 1 (4).
- `crits`: whether a natural 20 and a natural 1 decide a check (yes).
- `dcs`: the DCs of trivial, easy, standard, hard and extreme (`5 10 15 20 25`).
- `public`: whether anyone may read anyone's sheet (no).
- `traits`: the abilities and skills. `+config/add d20/traits/climb=Climb` adds one, then `+config d20/traits/climb/ability=str` says what it adds.
- `foes`: the bestiary. `+config/add d20/foes/kobold=Kobold` adds one, then `+config d20/foes/kobold/hp=5` and the rest set it up.

Removing a trait leaves the ledger as it is, but the sheet stops showing it.
