`+config atomic-robo` lists the settings and `+config atomic-robo/<setting>=<value>` changes one (`config.admin`):

- `ratings`: the modes' ratings, one per mode (`3 2 1`). `points`: skill points each (3).
- `stress`: physical and mental boxes before the modes add theirs (2). `physical`, `mental`: the skills that add them.
- `scale_effect`: what each step of scale does: `roll` (+1 to the larger), `harm` (2 shifts) or `both`.
- `machine_scale`: the scale a new machine starts at (giant). `machine_boxes`: a machine's stress boxes (3).
- `brainstorm_difficulty`: the first fact's difficulty (3). `brainstorm_point`: whether joining a brainstorm pays a fate point (yes).
- `modes`: the modes, each with its skills and whether it is weird. `+config/add atomic-robo/modes/spy=Spy` adds one.
- `scales`: the scales and their steps.

A new science is a skill: `+config/add fate/skills/<key>=<label>`, then add its key to the Science mode's skills.
