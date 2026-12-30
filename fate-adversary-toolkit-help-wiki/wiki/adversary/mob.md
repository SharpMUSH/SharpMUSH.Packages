`+adversary/mob <filler>[=<how many>]` brings 2 to 12 copies of a filler into the encounter you run as one NPC, `<name> x<n>`. Three when you leave the number out.

- The group has the filler's skills, one higher for every two fillers in it, to Great (+4) at most.
- Its stress track is every filler's boxes in a row. `+encounter/harm` marks them from the left, and a hit can take out several fillers at once.
- As fillers go down, its skills drop to match. The harm message says how many are still up.

Only an NPC with no consequences, a filler, groups into a mob.

For example:

`+adversary/mob Grunt=4`

Output: `[ADVERSARY] Gina brings in Grunt x4: 4 of 4 up, Fight Good (+3); [ ] | [ ] | [ ] | [ ].`

`+encounter/harm Grunt=2`

Output: `[SHEET] Grunt x4 takes a hit of 2 shifts. Physical stress boxes 1 and 2 take it all. 2 of 4 still up: Fight Fair (+2).`
