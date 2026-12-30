`+check <skill>` rolls four Fate dice, each -1, 0 or +1, and adds the skill's rating, where the room sees it.

- `+check <skill>=<opposition>` rolls against an opposition: a number, a ladder word such as `fair`, or a difficulty: trivial, easy, standard, hard or extreme (+0 to +4 unless your game changed them).
- `+check <skill>+<n>` or `-<n>` adds or takes away a number for this roll, such as +2 for an invoked aspect: `+check fight+2=good`.
- `/private` rolls where only you see it.

Each step above the opposition is a shift. Below it you fail; level with it is a tie; one or two shifts are a success; three or more succeed with style. Every check is kept under a number that `rollinfo()` reads back.

For example:

`+check fight=fair`

Output: `[SHEET] Alice rolls Fight: 4dF[1, 0, -1, 1] + 3 = 4 (Great) against Fair (+2): success, 2 shifts (roll 42)`

**See also:** [[sheet|help:sheet-fate.sheet]]
