`+check <action>` rolls one six-sided die per point of the action's rating and reads the highest, where the room sees it. An action rated 0 rolls two dice and reads the lower.

- `+check <action>=<position>` names the position: controlled, risky or desperate, or a difficulty: trivial, easy, standard, hard or extreme.
- `+check <action>+<n>` or `-<n>` adds or takes dice, such as +1 for help or for pushing yourself: `+check wreck+1=risky`.
- `/private` rolls where only you see it. `+check/resist <attribute>` resists a consequence: see [[+help check/resist|help:sheet-fitd.check/resist]].

A 6 is a full success, 4 or 5 a partial success (you do it, with a cost), 1 to 3 a bad outcome. Two 6s or more are a critical. Every check is kept under a number that `rollinfo()` reads back.

For example:

`+check skirmish=risky`

Output: `[SHEET] Alice rolls Skirmish (risky): 2d6kh1[(3), 6] = 6: a full success (roll 42)`

**See also:** [[sheet|help:sheet-fitd.sheet]] · [[encounter|help:sheet-fitd.encounter]] · [[clock|help:sheet-fitd.clock]]
