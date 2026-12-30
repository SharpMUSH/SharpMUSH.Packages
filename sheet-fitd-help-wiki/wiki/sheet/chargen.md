Making a character is one step: share out the starting action dots, 7 unless your game changed that, at most 2 in one action. `+sheet/chargen` shows how far you are.

- `+sheet/set <action>=<rating>` rates an action: `+sheet/set skirmish=2`.
- `+sheet/set <action>=` puts it back to 0 and frees its dots.

Higher ratings come from advances after approval.

For example:

`+sheet/set prowl=2`

Output: `[SHEET] Done: Prowl is 2 on Alice's sheet. Next: +sheet/set <action>=<rating>. 3 of 7 dots left to give.`

When every dot is given, your sheet is complete. Once you are approved, staff change it.
