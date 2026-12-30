`+check <skill>` rolls 1d100 against the skill's percentage, where the room sees it. Equal or under succeeds.

- `+check <characteristic>` makes a characteristic roll, five times the characteristic: `+check dex` or `+check agility`.
- `+check <skill>=<difficulty>`: easy doubles the chance, difficult halves it, automatic needs no roll and impossible fails. The words trivial, easy, standard, hard and extreme work too.
- `+check <skill>+<n>` or `-<n>` adds or takes percent: `+check spot-20=easy`.
- `/private` rolls where only you see it.

A roll of a twentieth of the chance or less is a critical success, a fifth or less a special success. 96 to 00 can fumble: the higher the chance, the narrower that range, down to 00 alone at 81% and above. A skill with a base of 5% or more always succeeds on 01 to 05. Every check is kept under a number that `rollinfo()` reads back.

For example:

`+check climb=difficult`

Output: `[SHEET] Alice rolls Climb (55, difficult, halved: 28): 1d100[23] = 23: a success (roll 9)`

**See also:** [[sheet|help:sheet-brp.sheet]] · [[encounter|help:sheet-brp.encounter]]
