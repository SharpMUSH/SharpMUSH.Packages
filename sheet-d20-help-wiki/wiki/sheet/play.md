In play you keep your own hit points, coin and gear:

- `+sheet/damage <n>` takes hit points, down to 0. `+sheet/heal <n>` gives them back; `+sheet/heal all` heals every one.
- `+sheet/use <item>` spends one of an item: `+sheet/use healing potion`.
- `+sheet/coin -<n> [<reason>]` spends coin: `+sheet/coin -5 Rope`.

Once you are approved, staff add coin and gear. XP, coin and gear each keep a ledger of their own: `+sheet/log` shows the latest entries of each, who made them and why, and `+sheet/log xp`, `coin` or `gear` more of one. In an encounter these change your copy there, not your sheet. See [[+help encounter|help:sheet-d20.encounter]].

Staff give XP. Once you are approved, `+sheet/advance` spends 10 XP, unless your game changed that, on one of:

- `+sheet/advance level`: a level, so more hit points and in time a higher training bonus.
- `+sheet/advance <ability>`: +1 to its score, up to 20.
- `+sheet/advance <skill>`: untrained to trained, or trained to expert.

For example:

`+sheet/advance stealth`

Output: `[SHEET] Done: Alice advances: Stealth expert (10 XP spent).`
