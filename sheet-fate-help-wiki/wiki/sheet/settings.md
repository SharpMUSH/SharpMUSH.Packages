`+config fate` lists the settings and `+config fate/<setting>=<value>` changes one (`config.admin`):

- `mode`: `skills` (the skill list) or `approaches` (Careful, Clever, Flashy, Forceful, Quick and Sneaky).
- `cap`: the highest rating a player gives themselves (4, Great).
- `pyramid`: whether the sheet warns when it has more skills at a rating than at the one below (yes).
- `refresh`: fate points each session (3). `aspects`: how many aspects a sheet has (5). `stunts`: how many stunt slots (3; 0 for none).
- `opposition`: the opposition of trivial, easy, standard, hard and extreme (`0 1 2 3 4`).
- `public`: whether anyone may read anyone's sheet (no).
- `npcs`: how many NPCs each player may keep with `+npc` (50). Sheet keepers keep any number.
- `skills`, `approaches`: the two lists. `+config/add fate/skills/sail=Sail` adds a skill.
- `tracks`: the stress tracks and their boxes. `consequences`: the consequence slots and their shifts.

Removing a skill or a track leaves what characters had stored, but the sheet stops showing it.
