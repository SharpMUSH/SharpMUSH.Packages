Making a character takes two steps. `+sheet/chargen` shows each and what comes next.

1. `+sheet/set <ability>=<score>` gives an ability one of the starting scores, 15, 14, 13, 12, 10 and 8 unless your game changed them. `+sheet/set <ability>=` frees its score again.
2. `+sheet/set <skill>=trained` trains a skill, four of them unless your game changed that. `+sheet/set <skill>=untrained` takes one back.

A new character is level 1. Expert training and higher levels come from advances after approval.

`+sheet/gear <item>=<count>` and `+sheet/coin <n>` set what you start with.

For example:

`+sheet/set str=15`

Output: `[SHEET] Done: Strength is 15 on Alice's sheet. Next: +sheet/set <ability>=<score>. Left to give: 14, 13, 12, 10, and 8.`

When both steps are done, your sheet is complete. Once you are approved, staff change it.
