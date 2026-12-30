`+check <trait>` rolls 1d20 and adds what a trait adds, where the room sees it.

- `+check <trait>=<DC>` rolls against a number: `+check athletics=15`.
- `+check <trait>=<difficulty>` rolls against a difficulty: trivial, easy, standard, hard or extreme, DC 5 to 25 unless your game changed them.
- `+check <trait>+<n>` or `-<n>` adds or takes away a number for this roll: `+check stealth+2=hard`.
- `/private` rolls where only you see it. `/advantage` rolls two dice and keeps the higher, `/disadvantage` the lower.

Meeting the DC is a success. A natural 20 on the die is a critical success and a natural 1 a critical failure, whatever the total, unless your game turns that off. In an encounter you roll from your copy there. Every check is kept under a number that `rollinfo()` reads back.

For example:

`+check/advantage perception=15`

Output: `[SHEET] Alice checks Perception: 2d20kh[17, (4)] + 2 = 19 vs DC 15: success (roll 42)`

**See also:** [[sheet|help:sheet-d20.sheet]] · [[encounter|help:sheet-d20.encounter]]
