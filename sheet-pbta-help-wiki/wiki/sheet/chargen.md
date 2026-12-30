Making a character takes three steps. `+sheet/chargen` shows each and what comes next.

1. `+sheet/playbook` lists the playbooks; `+sheet/playbook <playbook>` picks one. If no stat is set yet, you get its suggested stats.
2. `+sheet/set <stat>=<number>` gives a stat one of the starting numbers, +2, +1, +1, 0, 0 and -1 unless your game changed them. `+sheet/set <stat>=` frees its number again.
3. `+sheet/take <move>` picks one of your playbook's other moves, as many as it says; `+sheet/drop <move>` gives one back.

Changing your playbook gives back the moves you picked from the old one.

For example:

`+sheet/set str=2`

Output: `[SHEET] Done: Str is +2 on Alice's sheet. Next: +sheet/take <move>, one of Stand Fast or Watchful Eye.`

When every step is done, your sheet is complete. Once you are approved, staff change it.
