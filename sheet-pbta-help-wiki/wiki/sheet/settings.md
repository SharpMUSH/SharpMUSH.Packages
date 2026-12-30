`+config pbta` lists the settings and `+config pbta/<setting>=<value>` changes one (`config.admin`):

- `array`: the starting numbers a new character gives their stats (`2 1 1 0 0 -1`).
- `max`: the highest a stat goes (+3).
- `advance`: the XP an advance costs (5).
- `critical`: whether 12 or more is a critical hit (no).
- `modifiers`: what easy, standard, hard and extreme add (`1 0 -1 -2`).
- `public`: whether anyone may read anyone's sheet (no).
- `stats`, `moves` and `playbooks`: the lists. A move names its stat (several to choose from, or none), its playbook (none for a basic move), its text and what each result says. A playbook has suggested stats, starting moves, and how many other moves a new character picks.

For example, `+config/add pbta/moves/sneak=Sneak` adds a move; `+config pbta/moves/sneak/stat=dex` makes it roll with Dex.

Removing a stat or a move leaves the ledger as it is, but the sheet stops showing it.
