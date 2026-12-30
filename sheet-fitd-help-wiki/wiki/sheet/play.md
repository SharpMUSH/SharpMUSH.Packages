In play you keep your own stress, trauma, harm and coin:

- `+sheet/stress +<n>` marks stress, `-<n>` clears some, `<n>` sets it, `clear` empties it. Past 9 it clears and a trauma is due: `+sheet/trauma <trauma>`, such as cold, haunted, reckless or vicious. At four the character retires.
- `+sheet/harm <level>=<harm>` takes harm at level 1, 2 or 3: `+sheet/harm 2=Cracked ribs`. A full level pushes it up one. `+sheet/harm <level>=` clears a level.
- `+sheet/coin -<n> [<reason>]` spends coin: `+sheet/coin -2 Bribe`.

Staff give coin and XP. Each attribute has its own XP. `+sheet/advance <action>` spends 6 XP of the action's attribute, unless your game changed that, on +1 to its rating, up to 4. XP and coin each keep a ledger: `+sheet/log` shows the latest entries, who made them and why.

In an encounter, stress, trauma, harm and coin change your copy there. See [[+help encounter|help:sheet-fitd.encounter]].

For example:

`+sheet/advance skirmish`

Output: `[SHEET] Done: Alice advances: Skirmish 3 (6 Prowess XP spent).`
