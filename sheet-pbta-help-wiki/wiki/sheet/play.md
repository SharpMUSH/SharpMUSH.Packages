In play you keep your own forward, ongoing and hold:

- `+sheet/forward <number>` gives you forward: it is added to your next roll, then spent. `+sheet/forward 0` clears it.
- `+sheet/ongoing <number>` gives you ongoing: it is added to every roll until you clear it with `+sheet/ongoing 0`.
- `+sheet/hold <move>=<number>` records hold a move gave you, such as `+sheet/hold defend=3`. Set it lower as you spend it; 0 clears it.
- `+sheet/harm <number>` marks harm you take; `+sheet/heal <number>` or `all` takes it off. At the most harm, 6 unless your game changed it, you are out of action.

In an encounter these change your copy there, not your sheet. See [[+help encounter|help:sheet-pbta.encounter]].

Staff give XP; `+sheet/log` shows your XP ledger, every change with who made it and why. Once you are approved, `+sheet/advance <stat>` spends 5 XP on +1 to a stat, up to +3, and `+sheet/advance <move>` on a move from your playbook, unless your game changed the numbers.

For example:

`+sheet/advance wis`

Output: `[SHEET] Done: Alice advances: Wis is +2 now (5 XP spent).`
