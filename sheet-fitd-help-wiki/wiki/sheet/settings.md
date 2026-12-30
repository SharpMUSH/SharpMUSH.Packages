`+config fitd` lists the settings and `+config fitd/<setting>=<value>` changes one (`config.admin`):

- `dots`: the action dots a new character shares out (7). `cap`: the most in one action while making a character (2).
- `advance`: the XP of one attribute an advance costs (6).
- `stress`: how much stress a character holds (9). `trauma`: traumas before retiring (4).
- `positions`: the position of trivial, easy, standard, hard and extreme (`none controlled risky desperate desperate`). `none` means no roll: it simply succeeds.
- `dice`: dice added or taken at each difficulty (`0 0 0 0 -1`).
- `public`: whether anyone may read anyone's sheet (no).
- `actions`, `attributes`: the two lists. `+config/add fitd/actions/ride=Ride` adds an action; set its `attribute` field.

Removing an action leaves what characters had stored, but the sheet stops showing it.
