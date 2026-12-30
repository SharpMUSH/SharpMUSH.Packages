`+check <stat>` makes an action roll where the room sees it: a six-sided die plus the stat is the action score, no more than 10, against two ten-sided challenge dice.

- `+check <stat>+<n>` or `-<n>` adds or takes from the action score, such as +1 from an asset: `+check iron+1`.
- `+check <stat>=<difficulty>`: trivial adds 2, easy 1, standard nothing, hard takes 1 and extreme 2.
- `/private` rolls where only you see it.

Beating both challenge dice is a strong hit, one a weak hit, neither a miss; a tie goes to the die. Both challenge dice the same is a match. In an encounter, your copy's stats roll. Every check is kept under a number that `rollinfo()` reads back.

For example:

`+check iron+1`

Output: `[SHEET] Alice rolls Iron: 1d6[4] + 4 = 8 vs 5 and 9: a weak hit (roll 42)`

**See also:** [[sheet|help:sheet-ironsworn.sheet]] · [[vow|help:sheet-ironsworn.vow]] · [[encounter|help:sheet-ironsworn.encounter]]
