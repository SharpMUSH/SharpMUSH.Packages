`+check <move>` makes a move: it rolls two six-sided dice and adds the stat the move names, where the room sees it.

- 10 or more is a full hit, 7 to 9 a partial hit, 6 or less a miss. Under the roll you see what the move says for that result.
- A move that lets you choose the stat takes it after a `/`: `+check defy danger/dex`.
- `+check <stat>` rolls a stat alone, for anything no move covers.
- `+check <move>+<n>` or `-<n>` adds or takes away a number for this roll, such as your bond when you aid someone: `+check aid+1`.
- `+check <move>=<difficulty>` adds the difficulty's modifier: easy +1, standard +0, hard -1, extreme -2 unless your game changed them. A trivial task needs no roll.
- `/private` rolls where only you see it.

Your forward and ongoing are added, and the forward is spent. In an encounter you roll from your copy there. Every roll is kept under a number that `rollinfo()` reads back.

For example:

`+check hack and slash`

Output: `[SHEET] Alice rolls Hack and Slash (+Str): 2d6[4, 5] + 2 = 11: a full hit (roll 42)`

**See also:** [[sheet|help:sheet-pbta.sheet]] · [[encounter|help:sheet-pbta.encounter]]
