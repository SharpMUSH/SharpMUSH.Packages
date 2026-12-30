In play you keep your own hit points, power points and coin:

- `+sheet/hp -<n>` loses hit points, `+<n>` gets some back, `<n>` sets them, `full` fills them. `+sheet/pp` does the same for power points.
- `+sheet/coin -<n> [<reason>]` spends coin: `+sheet/coin -20 Train ticket`. Staff give it.

A successful `+check` on a skill marks it for an experience check. Once you are approved, `+sheet/improve` rolls 1d100 for each marked skill: over its percentage, it rises by 1d6, unless your game changed the die. The marks clear. Each gain is an entry on `+sheet/ledger`. `+sheet/log` shows your coin ledger, every change with who made it and why.

In an encounter, hit points, power points, coin and marks change your copy there. See [[+help encounter|help:sheet-brp.encounter]].

For example:

`+sheet/improve`

Output: `[SHEET] Done: Alice's experience checks: Climb rolled 72 over 55%: +4, now 59%.`
