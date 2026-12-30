`+check <attribute>+<attribute>` rolls the dice of two attributes, as they are now, where the room sees it. The two can be the same: `+check mig+mig`.

- `=<difficulty>` adds a Difficulty Level: trivial 5, easy 7, standard or normal 10, hard 13, extreme or very hard 16, or a number.
- `+<n>` or `-<n>` at the end adds or takes from the total: `+check dex+ins+2=13`.
- `/private` rolls where only you see it.
- `+check init` rolls Dexterity + Insight with your Initiative bonus added.

The total reaching the Difficulty Level is a success. Both dice the same and 6 or more is a critical success; both 1 is a fumble, which fails and gives you a Fabula Point. The high roll is the larger die.

For example:

`+check dex+ins=normal`

Output: `[SHEET] Alice rolls Dexterity + Insight: d10[7] + d8[4] = 11 vs 10: a success, high roll 7 (roll 42)`

See [[+help check/invoke|help:sheet-fabula.check/invoke]] for rerolls and bonds, and [[+help check/group|help:sheet-fabula.check/group]] for group checks.

**See also:** [[sheet|help:sheet-fabula.sheet]]
